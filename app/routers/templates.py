from fastapi import APIRouter

router = APIRouter()

templates = []

@router.post("/")
def create_template(name: str, content: str):
    template = {"name": name, "content": content}
    templates.append(template)
    return {"message": "Plantilla creada", "template": template}

@router.get("/")
def list_templates():
    return {"templates": templates}
