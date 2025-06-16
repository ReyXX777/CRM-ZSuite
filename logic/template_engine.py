# logic/template_engine.py
class TemplateEngine:
    def render_template(self, name, context):
        return f"Rendered {name} with {context}"