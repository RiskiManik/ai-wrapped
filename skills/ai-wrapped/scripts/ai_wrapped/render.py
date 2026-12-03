"""Inline stats + UI strings into the single-file HTML template."""
import json

PLACEHOLDER = "/*AI_WRAPPED_DATA*/"


def render_html(template, stats, i18n):
    if PLACEHOLDER not in template:
        raise ValueError("template is missing the %s placeholder" % PLACEHOLDER)
    # "<" is escaped so no chat title can close the <script> block.
    payload = json.dumps({"stats": stats, "i18n": i18n}).replace("<", "\\u003c")
    return template.replace(PLACEHOLDER, payload, 1)
