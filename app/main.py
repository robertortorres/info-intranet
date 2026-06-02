import os
from fastapi import FastAPI, Request, Depends, Form, HTTPException, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from python_slugify import slugify
import shutil, uuid, pathlib

from .models import Base, engine, get_db, User, Section, Item
from .auth import (
    hash_password, verify_password, create_token,
    get_current_user_payload, require_viewer,
    require_admin_or_editor, require_admin,
)
from .seed import seed_database

# ── Bootstrap ──────────────────────────────────────────
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Portal Medsel", docs_url=None, redoc_url=None)

BASE_DIR  = pathlib.Path(__file__).parent.parent
UPLOAD_DIR = pathlib.Path("/app/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app.mount("/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads")
app.mount("/static",  StaticFiles(directory=str(BASE_DIR / "static")), name="static")

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

# Seed on first run
@app.on_event("startup")
def on_startup():
    db = next(get_db())
    try:
        seed_database(db)
    finally:
        db.close()


# ════════════════════════════════════════════════════════
# PORTAL PÚBLICO (sem login necessário)
# ════════════════════════════════════════════════════════

@app.get("/", response_class=HTMLResponse)
def portal_home(request: Request, db: Session = Depends(get_db)):
    sections = db.query(Section).filter(Section.active == True).order_by(Section.order).all()
    return templates.TemplateResponse("portal/home.html", {
        "request": request, "sections": sections
    })


@app.get("/s/{slug}", response_class=HTMLResponse)
def portal_section(slug: str, request: Request, db: Session = Depends(get_db)):
    section = db.query(Section).filter(Section.slug == slug, Section.active == True).first()
    if not section:
        raise HTTPException(404)
    items = db.query(Item).filter(Item.section_id == section.id, Item.active == True).order_by(Item.order).all()
    sections = db.query(Section).filter(Section.active == True).order_by(Section.order).all()
    return templates.TemplateResponse("portal/section.html", {
        "request": request, "section": section, "items": items, "sections": sections
    })


@app.get("/i/{item_id}", response_class=HTMLResponse)
def portal_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id, Item.active == True).first()
    if not item:
        raise HTTPException(404)
    section = item.section
    sections = db.query(Section).filter(Section.active == True).order_by(Section.order).all()
    return templates.TemplateResponse("portal/item.html", {
        "request": request, "item": item, "section": section, "sections": sections
    })


# ════════════════════════════════════════════════════════
# ADMIN – LOGIN / LOGOUT
# ════════════════════════════════════════════════════════

@app.get("/admin", response_class=HTMLResponse)
@app.get("/admin/", response_class=HTMLResponse)
def admin_root(request: Request):
    payload = get_current_user_payload(request)
    if payload:
        return RedirectResponse("/admin/dashboard")
    return RedirectResponse("/admin/login")


@app.get("/admin/login", response_class=HTMLResponse)
def admin_login_page(request: Request, error: str = ""):
    payload = get_current_user_payload(request)
    if payload:
        return RedirectResponse("/admin/dashboard")
    return templates.TemplateResponse("admin/login.html", {"request": request, "error": error})


@app.post("/admin/login")
def admin_login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.username == username, User.active == True).first()
    if not user or not verify_password(password, user.password):
        return templates.TemplateResponse("admin/login.html", {
            "request": request, "error": "Usuário ou senha incorretos."
        })
    token = create_token({"sub": str(user.id), "username": user.username, "role": user.role, "name": user.name})
    resp = RedirectResponse("/admin/dashboard", status_code=303)
    resp.set_cookie("medsel_token", token, httponly=True, samesite="lax", max_age=3600 * 8)
    return resp


@app.get("/admin/logout")
def admin_logout():
    resp = RedirectResponse("/admin/login", status_code=303)
    resp.delete_cookie("medsel_token")
    return resp


# ════════════════════════════════════════════════════════
# ADMIN – DASHBOARD
# ════════════════════════════════════════════════════════

@app.get("/admin/dashboard", response_class=HTMLResponse)
def admin_dashboard(request: Request, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload:
        return RedirectResponse("/admin/login")
    sections = db.query(Section).order_by(Section.order).all()
    total_items = db.query(Item).count()
    total_users = db.query(User).count()
    return templates.TemplateResponse("admin/dashboard.html", {
        "request": request, "user": payload,
        "sections": sections, "total_items": total_items, "total_users": total_users
    })


# ════════════════════════════════════════════════════════
# ADMIN – SEÇÕES
# ════════════════════════════════════════════════════════

@app.get("/admin/sections", response_class=HTMLResponse)
def admin_sections(request: Request, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")
    sections = db.query(Section).order_by(Section.order).all()
    return templates.TemplateResponse("admin/sections.html", {
        "request": request, "user": payload, "sections": sections
    })


@app.get("/admin/sections/new", response_class=HTMLResponse)
def admin_section_new(request: Request):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")
    return templates.TemplateResponse("admin/section_form.html", {
        "request": request, "user": payload, "section": None, "error": ""
    })


@app.post("/admin/sections/new")
def admin_section_create(
    request: Request,
    name: str = Form(...),
    icon: str = Form("📁"),
    order: int = Form(99),
    db: Session = Depends(get_db),
):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")
    slug = slugify(name)
    if db.query(Section).filter(Section.slug == slug).first():
        slug = f"{slug}-{uuid.uuid4().hex[:4]}"
    sec = Section(slug=slug, name=name, icon=icon, order=order)
    db.add(sec); db.commit()
    return RedirectResponse("/admin/sections", status_code=303)


@app.get("/admin/sections/{section_id}/edit", response_class=HTMLResponse)
def admin_section_edit(section_id: int, request: Request, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")
    section = db.query(Section).get(section_id)
    if not section:
        raise HTTPException(404)
    return templates.TemplateResponse("admin/section_form.html", {
        "request": request, "user": payload, "section": section, "error": ""
    })


@app.post("/admin/sections/{section_id}/edit")
def admin_section_update(
    section_id: int, request: Request,
    name: str = Form(...), icon: str = Form("📁"), order: int = Form(99),
    active: str = Form("on"),
    db: Session = Depends(get_db),
):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")
    section = db.query(Section).get(section_id)
    if not section:
        raise HTTPException(404)
    section.name = name; section.icon = icon
    section.order = order; section.active = (active == "on")
    db.commit()
    return RedirectResponse("/admin/sections", status_code=303)


@app.post("/admin/sections/{section_id}/delete")
def admin_section_delete(section_id: int, request: Request, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] != "admin":
        return RedirectResponse("/admin/login")
    section = db.query(Section).get(section_id)
    if section:
        db.delete(section); db.commit()
    return RedirectResponse("/admin/sections", status_code=303)


# ════════════════════════════════════════════════════════
# ADMIN – ITENS
# ════════════════════════════════════════════════════════

@app.get("/admin/items", response_class=HTMLResponse)
def admin_items(request: Request, section_id: int = None, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")
    query = db.query(Item)
    if section_id:
        query = query.filter(Item.section_id == section_id)
    items = query.order_by(Item.section_id, Item.order).all()
    sections = db.query(Section).order_by(Section.order).all()
    cur_section = db.query(Section).get(section_id) if section_id else None
    return templates.TemplateResponse("admin/items.html", {
        "request": request, "user": payload,
        "items": items, "sections": sections, "cur_section": cur_section
    })


@app.get("/admin/items/new", response_class=HTMLResponse)
def admin_item_new(request: Request, section_id: int = None, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")
    sections = db.query(Section).order_by(Section.order).all()
    return templates.TemplateResponse("admin/item_form.html", {
        "request": request, "user": payload,
        "item": None, "sections": sections,
        "preselect_section": section_id, "error": ""
    })


@app.post("/admin/items/new")
async def admin_item_create(
    request: Request,
    section_id: int = Form(...),
    title: str = Form(...),
    kind: str = Form("link"),
    url: str = Form(""),
    description: str = Form(""),
    content: str = Form(""),
    order: int = Form(99),
    image: UploadFile = File(None),
    db: Session = Depends(get_db),
):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")

    slug = slugify(title)
    existing = db.query(Item).filter(Item.section_id == section_id, Item.slug == slug).first()
    if existing:
        slug = f"{slug}-{uuid.uuid4().hex[:4]}"

    image_path = ""
    if image and image.filename:
        ext = pathlib.Path(image.filename).suffix
        fname = f"{uuid.uuid4().hex}{ext}"
        dest = UPLOAD_DIR / fname
        with open(dest, "wb") as f:
            shutil.copyfileobj(image.file, f)
        image_path = f"/uploads/{fname}"

    item = Item(
        section_id=section_id, title=title, slug=slug,
        kind=kind, url=url, description=description,
        content=content, order=order, image_path=image_path,
    )
    db.add(item); db.commit()
    return RedirectResponse(f"/admin/items?section_id={section_id}", status_code=303)


@app.get("/admin/items/{item_id}/edit", response_class=HTMLResponse)
def admin_item_edit(item_id: int, request: Request, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")
    item = db.query(Item).get(item_id)
    if not item:
        raise HTTPException(404)
    sections = db.query(Section).order_by(Section.order).all()
    return templates.TemplateResponse("admin/item_form.html", {
        "request": request, "user": payload,
        "item": item, "sections": sections,
        "preselect_section": item.section_id, "error": ""
    })


@app.post("/admin/items/{item_id}/edit")
async def admin_item_update(
    item_id: int, request: Request,
    section_id: int = Form(...),
    title: str = Form(...),
    kind: str = Form("link"),
    url: str = Form(""),
    description: str = Form(""),
    content: str = Form(""),
    order: int = Form(99),
    active: str = Form("on"),
    image: UploadFile = File(None),
    db: Session = Depends(get_db),
):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")
    item = db.query(Item).get(item_id)
    if not item:
        raise HTTPException(404)

    if image and image.filename:
        ext = pathlib.Path(image.filename).suffix
        fname = f"{uuid.uuid4().hex}{ext}"
        dest = UPLOAD_DIR / fname
        with open(dest, "wb") as f:
            shutil.copyfileobj(image.file, f)
        item.image_path = f"/uploads/{fname}"

    item.section_id = section_id; item.title = title
    item.kind = kind; item.url = url
    item.description = description; item.content = content
    item.order = order; item.active = (active == "on")
    db.commit()
    return RedirectResponse(f"/admin/items?section_id={section_id}", status_code=303)


@app.post("/admin/items/{item_id}/delete")
def admin_item_delete(item_id: int, request: Request, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] not in ("admin", "editor"):
        return RedirectResponse("/admin/login")
    item = db.query(Item).get(item_id)
    if item:
        sid = item.section_id
        db.delete(item); db.commit()
        return RedirectResponse(f"/admin/items?section_id={sid}", status_code=303)
    return RedirectResponse("/admin/items", status_code=303)


# ════════════════════════════════════════════════════════
# ADMIN – USUÁRIOS
# ════════════════════════════════════════════════════════

@app.get("/admin/users", response_class=HTMLResponse)
def admin_users(request: Request, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] != "admin":
        return RedirectResponse("/admin/login")
    users = db.query(User).order_by(User.id).all()
    return templates.TemplateResponse("admin/users.html", {
        "request": request, "user": payload, "users": users
    })


@app.get("/admin/users/new", response_class=HTMLResponse)
def admin_user_new(request: Request):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] != "admin":
        return RedirectResponse("/admin/login")
    return templates.TemplateResponse("admin/user_form.html", {
        "request": request, "user": payload, "editing": None, "error": ""
    })


@app.post("/admin/users/new")
def admin_user_create(
    request: Request,
    username: str = Form(...), name: str = Form(...),
    password: str = Form(...), role: str = Form("viewer"),
    db: Session = Depends(get_db),
):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] != "admin":
        return RedirectResponse("/admin/login")
    if db.query(User).filter(User.username == username).first():
        return templates.TemplateResponse("admin/user_form.html", {
            "request": request, "user": payload, "editing": None,
            "error": "Usuário já existe."
        })
    u = User(username=username, name=name, password=hash_password(password), role=role)
    db.add(u); db.commit()
    return RedirectResponse("/admin/users", status_code=303)


@app.get("/admin/users/{user_id}/edit", response_class=HTMLResponse)
def admin_user_edit(user_id: int, request: Request, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] != "admin":
        return RedirectResponse("/admin/login")
    editing = db.query(User).get(user_id)
    if not editing:
        raise HTTPException(404)
    return templates.TemplateResponse("admin/user_form.html", {
        "request": request, "user": payload, "editing": editing, "error": ""
    })


@app.post("/admin/users/{user_id}/edit")
def admin_user_update(
    user_id: int, request: Request,
    username: str = Form(...), name: str = Form(...),
    password: str = Form(""), role: str = Form("viewer"),
    active: str = Form("on"),
    db: Session = Depends(get_db),
):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] != "admin":
        return RedirectResponse("/admin/login")
    editing = db.query(User).get(user_id)
    if not editing:
        raise HTTPException(404)
    editing.username = username; editing.name = name
    editing.role = role; editing.active = (active == "on")
    if password:
        editing.password = hash_password(password)
    db.commit()
    return RedirectResponse("/admin/users", status_code=303)


@app.post("/admin/users/{user_id}/delete")
def admin_user_delete(user_id: int, request: Request, db: Session = Depends(get_db)):
    payload = get_current_user_payload(request)
    if not payload or payload["role"] != "admin":
        return RedirectResponse("/admin/login")
    if int(payload["sub"]) == user_id:
        return RedirectResponse("/admin/users", status_code=303)
    u = db.query(User).get(user_id)
    if u:
        db.delete(u); db.commit()
    return RedirectResponse("/admin/users", status_code=303)
