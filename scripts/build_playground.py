import argparse
import json
import os
from pathlib import Path
import re
import urllib.parse
import urllib.request


ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DOCS_DIR = ROOT_DIR / "docs"
DEFAULT_CATALOG_URL = (
    "https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/catalog.json"
)
DEFAULT_LOCAL_CATALOG = ROOT_DIR.parent / "gingaf" / "examples" / "catalog.json"
EXAMPLES_BASE_URL = (
    "https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples"
)
PLAYGROUND_BASE_URL = "/gingaf/playground/"
EMBED_CONTROLS_MODE = "playOnly"
NON_ELEMENT_FILES = {"about.md", "footer.md"}
ELEMENTS_WITHOUT_PLAYGROUND = {
    "ncl",
    "head",
    "body",
    "regionbase",
    "descriptorbase",
    "transitionbase",
    "connectorbase",
    "rulebase",
    "importeddocumentbase",
}

I18N = {
    "en": (
        "Explore the `<{tag}>` example below:",
        "Explore the `<{tag}>` examples below:",
        "Ginga Playground examples",
    ),
    "pt": (
        "Explore o exemplo de `<{tag}>` abaixo:",
        "Explore os exemplos de `<{tag}>` abaixo:",
        "Exemplos do Ginga Playground",
    ),
    "es": (
        "Explore el ejemplo de `<{tag}>` a continuación:",
        "Explore los ejemplos de `<{tag}>` a continuación:",
        "Ejemplos de Ginga Playground",
    ),
}

NCL_OVERVIEW_I18N = {
    "en": (
        "Explore the Ginga-NCL example below:",
        "Explore the Ginga-NCL examples below:",
        "Ginga Playground examples",
    ),
    "pt": (
        "Explore o exemplo de Ginga-NCL abaixo:",
        "Explore os exemplos de Ginga-NCL abaixo:",
        "Exemplos do Ginga Playground",
    ),
    "es": (
        "Explore el ejemplo de Ginga-NCL a continuación:",
        "Explore los ejemplos de Ginga-NCL a continuación:",
        "Ejemplos de Ginga Playground",
    ),
}

HTML_I18N = {
    "en": (
        "Explore the Ginga-HTML5 example below:",
        "Explore the Ginga-HTML5 examples below:",
        "Ginga Playground examples",
    ),
    "pt": (
        "Explore o exemplo de Ginga-HTML5 abaixo:",
        "Explore os exemplos de Ginga-HTML5 abaixo:",
        "Exemplos do Ginga Playground",
    ),
    "es": (
        "Explore el ejemplo de Ginga-HTML5 a continuación:",
        "Explore los ejemplos de Ginga-HTML5 a continuación:",
        "Ejemplos de Ginga Playground",
    ),
}

CCWS_I18N = {
    "en": (
        "Explore the Ginga-CC WebServices example below:",
        "Explore the Ginga-CC WebServices examples below:",
        "Ginga Playground examples",
    ),
    "pt": (
        "Explore o exemplo de Ginga-CC WebServices abaixo:",
        "Explore os exemplos de Ginga-CC WebServices abaixo:",
        "Exemplos do Ginga Playground",
    ),
    "es": (
        "Explore el ejemplo de Ginga-CC WebServices a continuación:",
        "Explore los ejemplos de Ginga-CC WebServices a continuación:",
        "Ejemplos de Ginga Playground",
    ),
}

EXAMPLES_HEADING = {
    "en": "### Examples { data-search-exclude }",
    "pt": "### Exemplos { data-search-exclude }",
    "es": "### Ejemplos { data-search-exclude }",
}

HANDBOOK_EXAMPLE_DESCRIPTIONS = {
    "area": {
        "en": "This example defines a temporal `<area>` anchor inside a video `<media>` object.",
        "pt": "Este exemplo define uma âncora temporal `<area>` dentro de um objeto `<media>` de vídeo.",
        "es": "Este ejemplo define un ancla temporal `<area>` dentro de un objeto `<media>` de video.",
    },
    "assessmentstatement": {
        "en": "This example uses `<assessmentStatement>` inside a connector to check a property before triggering an action.",
        "pt": "Este exemplo usa `<assessmentStatement>` em um conector para verificar uma propriedade antes de disparar uma ação.",
        "es": "Este ejemplo usa `<assessmentStatement>` en un conector para evaluar una propiedad antes de activar una acción.",
    },
    "attributeassessment": {
        "en": "This example uses `<attributeAssessment>` to read a node attribute as part of a connector condition.",
        "pt": "Este exemplo usa `<attributeAssessment>` para ler um atributo de nó como parte de uma condição de conector.",
        "es": "Este ejemplo usa `<attributeAssessment>` para leer un atributo de nodo como parte de una condición de conector.",
    },
    "bind": {
        "en": "This example uses `<bind>` to associate media components with the `onBegin` and `start` roles of a causal connector.",
        "pt": "Este exemplo usa `<bind>` para associar componentes de mídia aos papéis `onBegin` e `start` de um conector causal.",
        "es": "Este ejemplo usa `<bind>` para asociar componentes de medios a los roles `onBegin` y `start` de un conector causal.",
    },
    "bindparam": {
        "en": "This example passes a delay parameter to a specific `<bind>` element using `<bindParam>`.",
        "pt": "Este exemplo passa um parâmetro de atraso para um `<bind>` específico usando `<bindParam>`.",
        "es": "Este ejemplo pasa un parámetro de retardo a un `<bind>` específico mediante `<bindParam>`.",
    },
    "bindrule": {
        "en": "This example maps a test rule to a switch alternative using `<bindRule>`.",
        "pt": "Este exemplo associa uma regra de teste a uma alternativa de `<switch>` usando `<bindRule>`.",
        "es": "Este ejemplo asocia una regla de prueba con una alternativa de `<switch>` mediante `<bindRule>`.",
    },
    "causalconnector": {
        "en": "This example declares an `onBeginStart` `<causalConnector>` that starts one media object when another begins.",
        "pt": "Este exemplo declara um `<causalConnector>` `onBeginStart` que inicia uma mídia quando outra começa.",
        "es": "Este ejemplo declara un `<causalConnector>` `onBeginStart` que inicia un medio cuando comienza otro.",
    },
    "compositerule": {
        "en": "This example combines two test rules with an `and` operator inside a `<compositeRule>`.",
        "pt": "Este exemplo combina duas regras de teste com o operador `and` dentro de uma `<compositeRule>`.",
        "es": "Este ejemplo combina dos reglas de prueba con el operador `and` dentro de una `<compositeRule>`.",
    },
    "compoundaction": {
        "en": "This example runs multiple actions in parallel using `<compoundAction>` when a condition fires.",
        "pt": "Este exemplo executa múltiplas ações em paralelo usando `<compoundAction>` quando uma condição é satisfeita.",
        "es": "Este ejemplo ejecuta múltiples acciones en paralelo mediante `<compoundAction>` cuando se cumple una condición.",
    },
    "compoundcondition": {
        "en": "This example combines conditions with an `or` operator inside `<compoundCondition>`.",
        "pt": "Este exemplo combina condições com o operador `or` dentro de `<compoundCondition>`.",
        "es": "Este ejemplo combina condiciones con el operador `or` dentro de `<compoundCondition>`.",
    },
    "compoundstatement": {
        "en": "This example combines multiple assessment statements inside a `<compoundStatement>`.",
        "pt": "Este exemplo combina múltiplas sentenças de avaliação dentro de um `<compoundStatement>`.",
        "es": "Este ejemplo combina múltiples sentencias de evaluación dentro de un `<compoundStatement>`.",
    },
    "connectorbase": {
        "en": "This example groups reusable causal connectors inside a `<connectorBase>` in the document head.",
        "pt": "Este exemplo agrupa conectores causais reutilizáveis dentro de uma `<connectorBase>` no cabeçalho do documento.",
        "es": "Este ejemplo agrupa conectores causales reutilizables dentro de una `<connectorBase>` en la cabecera del documento.",
    },
    "connectorparam": {
        "en": "This example declares a reusable `delay` parameter on a connector using `<connectorParam>`.",
        "pt": "Este exemplo declara um parâmetro reutilizável `delay` em um conector usando `<connectorParam>`.",
        "es": "Este ejemplo declara un parámetro reutilizable `delay` en un conector mediante `<connectorParam>`.",
    },
    "context": {
        "en": "This example encapsulates a media node and its entry port inside a `<context>` composition.",
        "pt": "Este exemplo encapsula um nó de mídia e sua porta de entrada dentro de uma composição `<context>`.",
        "es": "Este ejemplo encapsula un nodo de medios y su puerto de entrada dentro de una composición `<context>`.",
    },
    "defaultcomponent": {
        "en": "This example defines a fallback `<defaultComponent>` selected when no `<bindRule>` matches.",
        "pt": "Este exemplo define um `<defaultComponent>` de fallback selecionado quando nenhuma `<bindRule>` é satisfeita.",
        "es": "Este ejemplo define un `<defaultComponent>` de respaldo seleccionado cuando ninguna `<bindRule>` coincide.",
    },
    "defaultdescriptor": {
        "en": "This example defines a `<defaultDescriptor>` fallback inside a `<descriptorSwitch>`.",
        "pt": "Este exemplo define um `<defaultDescriptor>` padrão dentro de um `<descriptorSwitch>`.",
        "es": "Este ejemplo define un `<defaultDescriptor>` predeterminado dentro de un `<descriptorSwitch>`.",
    },
    "descriptor": {
        "en": "This example links a `<media>` element to a screen `<region>` through a `<descriptor>`.",
        "pt": "Este exemplo associa um elemento `<media>` a uma `<region>` de tela por meio de um `<descriptor>`.",
        "es": "Este ejemplo vincula un elemento `<media>` a una `<region>` de pantalla mediante un `<descriptor>`.",
    },
    "descriptorbase": {
        "en": "This example organizes presentation descriptors inside a `<descriptorBase>` in `<head>`.",
        "pt": "Este exemplo organiza descritores de apresentação dentro de uma `<descriptorBase>` em `<head>`.",
        "es": "Este ejemplo organiza descriptores de presentación dentro de una `<descriptorBase>` en `<head>`.",
    },
    "descriptorparam": {
        "en": "This example sets presentation parameters on a descriptor using `<descriptorParam>`.",
        "pt": "Este exemplo configura parâmetros de apresentação em um descritor usando `<descriptorParam>`.",
        "es": "Este ejemplo configura parámetros de presentación en un descriptor mediante `<descriptorParam>`.",
    },
    "descriptorswitch": {
        "en": "This example selects between presentation descriptors based on receiver rules using `<descriptorSwitch>`.",
        "pt": "Este exemplo seleciona entre descritores de apresentação conforme regras do receptor usando `<descriptorSwitch>`.",
        "es": "Este ejemplo selecciona entre descriptores de presentación según reglas del receptor mediante `<descriptorSwitch>`.",
    },
    "head": {
        "en": "This example declares a `<regionBase>` and `<descriptorBase>` inside the document `<head>`.",
        "pt": "Este exemplo declara uma `<regionBase>` e uma `<descriptorBase>` dentro do `<head>` do documento.",
        "es": "Este ejemplo declara una `<regionBase>` y una `<descriptorBase>` dentro del `<head>` del documento.",
    },
    "importbase": {
        "en": "This example imports an external connector base into the current document using `<importBase>`.",
        "pt": "Este exemplo importa uma base de conectores externa no documento atual usando `<importBase>`.",
        "es": "Este ejemplo importa una base de conectores externa en el documento actual mediante `<importBase>`.",
    },
    "importeddocumentbase": {
        "en": "This example registers an external NCL document for reuse inside `<importedDocumentBase>`.",
        "pt": "Este exemplo registra um documento NCL externo para reuso dentro de `<importedDocumentBase>`.",
        "es": "Este ejemplo registra un documento NCL externo para su reutilización dentro de `<importedDocumentBase>`.",
    },
    "importncl": {
        "en": "This example imports another NCL document by alias using `<importNCL>`.",
        "pt": "Este exemplo importa outro documento NCL com um alias usando `<importNCL>`.",
        "es": "Este ejemplo importa otro documento NCL con un alias mediante `<importNCL>`.",
    },
    "link": {
        "en": "This example connects two media objects through a `<link>` referencing a causal connector.",
        "pt": "Este exemplo conecta dois objetos de mídia por meio de um `<link>` referenciando um conector causal.",
        "es": "Este ejemplo conecta dos objetos de medios mediante un `<link>` que referencia un conector causal.",
    },
    "linkparam": {
        "en": "This example supplies a connector parameter value at the `<link>` level using `<linkParam>`.",
        "pt": "Este exemplo fornece o valor de um parâmetro de conector no nível de `<link>` usando `<linkParam>`.",
        "es": "Este ejemplo proporciona el valor de un parámetro de conector a nivel de `<link>` mediante `<linkParam>`.",
    },
    "mapping": {
        "en": "This example maps a `<switchPort>` interface to an internal alternative component using `<mapping>`.",
        "pt": "Este exemplo mapeia a interface de um `<switchPort>` para um componente alternativo interno usando `<mapping>`.",
        "es": "Este ejemplo asigna la interfaz de un `<switchPort>` a un componente alternativo interno mediante `<mapping>`.",
    },
    "media": {
        "en": "These examples demonstrate `<media>` with five content types: image (`media_image.ncl`), video (`media_video.ncl`), NCLua script (`media_nclua.ncl`), embedded NCL (`media_ncl.ncl`), and HTML (`media_html.ncl`).",
        "pt": "Estes exemplos demonstram `<media>` com cinco tipos de conteúdo: imagem (`media_image.ncl`), vídeo (`media_video.ncl`), script NCLua (`media_nclua.ncl`), NCL embutido (`media_ncl.ncl`) e HTML (`media_html.ncl`).",
        "es": "Estos ejemplos demuestran `<media>` con cinco tipos de contenido: imagen (`media_image.ncl`), video (`media_video.ncl`), script NCLua (`media_nclua.ncl`), NCL incrustado (`media_ncl.ncl`) y HTML (`media_html.ncl`).",
    },
    "meta": {
        "en": "This example attaches document metadata key-value pairs using `<meta>`.",
        "pt": "Este exemplo associa pares chave-valor de metadados ao documento usando `<meta>`.",
        "es": "Este ejemplo adjunta pares clave-valor de metadatos al documento mediante `<meta>`.",
    },
    "metadata": {
        "en": "This example embeds structured RDF/Dublin Core metadata inside `<metadata>`.",
        "pt": "Este exemplo embute metadados estruturados em RDF/Dublin Core dentro de `<metadata>`.",
        "es": "Este ejemplo incrusta metadatos estructurados en RDF/Dublin Core dentro de `<metadata>`.",
    },
    "port": {
        "en": "This example exposes two entry points in the document body using `<port>` elements.",
        "pt": "Este exemplo expõe dois pontos de entrada no corpo do documento usando elementos `<port>`.",
        "es": "Este ejemplo expone dos puntos de entrada en el cuerpo del documento mediante elementos `<port>`.",
    },
    "property": {
        "en": "This example sets visual properties (`background` and `bounds`) on a `<media>` node using `<property>`.",
        "pt": "Este exemplo define propriedades visuais (`background` e `bounds`) em um nó `<media>` usando `<property>`.",
        "es": "Este ejemplo define propiedades visuales (`background` y `bounds`) en un nodo `<media>` mediante `<property>`.",
    },
    "region": {
        "en": "This example nests a child `<region>` inside a parent `<region>` using relative percentage coordinates.",
        "pt": "Este exemplo aninha uma `<region>` filha dentro de uma `<region>` pai usando coordenadas percentuais relativas.",
        "es": "Este ejemplo anida una `<region>` hija dentro de una `<region>` padre usando coordenadas porcentuales relativas.",
    },
    "regionbase": {
        "en": "This example defines a centered screen layout inside a `<regionBase>`.",
        "pt": "Este exemplo define um layout centralizado na tela dentro de uma `<regionBase>`.",
        "es": "Este ejemplo define un diseño centrado en pantalla dentro de una `<regionBase>`.",
    },
    "rule": {
        "en": "This example evaluates the receiver's `system.language` property with a `<rule>`.",
        "pt": "Este exemplo avalia a propriedade `system.language` do receptor usando uma `<rule>`.",
        "es": "Este ejemplo evalúa la propiedad `system.language` del receptor mediante una `<rule>`.",
    },
    "rulebase": {
        "en": "This example declares reusable test rules inside a `<ruleBase>` in the document head.",
        "pt": "Este exemplo declara regras de teste reutilizáveis dentro de uma `<ruleBase>` no cabeçalho do documento.",
        "es": "Este ejemplo declara reglas de prueba reutilizables dentro de una `<ruleBase>` en la cabecera del documento.",
    },
    "simpleaction": {
        "en": "This example triggers a `start` `<simpleAction>` inside a causal connector.",
        "pt": "Este exemplo dispara uma `<simpleAction>` `start` dentro de um conector causal.",
        "es": "Este ejemplo activa una `<simpleAction>` `start` dentro de un conector causal.",
    },
    "simplecondition": {
        "en": "This example listens for an `onBegin` event with `<simpleCondition>` to trigger a connected action.",
        "pt": "Este exemplo escuta um evento `onBegin` com `<simpleCondition>` para disparar uma ação conectada.",
        "es": "Este ejemplo escucha un evento `onBegin` con `<simpleCondition>` para disparar una acción conectada.",
    },
    "switch": {
        "en": "This example chooses between alternative media nodes at runtime using `<switch>` and a language rule.",
        "pt": "Este exemplo escolhe entre nós de mídia alternativos em tempo de execução usando `<switch>` e uma regra de idioma.",
        "es": "Este ejemplo elige entre nodos de medios alternativos en tiempo de ejecución mediante `<switch>` y una regla de idioma.",
    },
    "switchport": {
        "en": "This example exposes an external interface on a `<switch>` using `<switchPort>` and `<mapping>`.",
        "pt": "Este exemplo expõe uma interface externa em um `<switch>` usando `<switchPort>` e `<mapping>`.",
        "es": "Este ejemplo expone una interfaz externa en un `<switch>` mediante `<switchPort>` y `<mapping>`.",
    },
    "transition": {
        "en": "This example applies a `barWipe` `<transition>` effect to a media presentation.",
        "pt": "Este exemplo aplica um efeito `<transition>` do tipo `barWipe` a uma apresentação de mídia.",
        "es": "Este ejemplo aplica un efecto `<transition>` de tipo `barWipe` a una presentación de medios.",
    },
    "transitionbase": {
        "en": "This example declares a reusable `fade` transition inside a `<transitionBase>`.",
        "pt": "Este exemplo declara uma transição `fade` reutilizável dentro de uma `<transitionBase>`.",
        "es": "Este ejemplo declara una transición `fade` reutilizable dentro de una `<transitionBase>`.",
    },
    "valueassessment": {
        "en": "This example compares a property against a literal value using `<valueAssessment>`.",
        "pt": "Este exemplo compara uma propriedade com um valor literal usando `<valueAssessment>`.",
        "es": "Este ejemplo compara una propiedad con un valor literal mediante `<valueAssessment>`.",
    },
}

CCWS_EXAMPLE_NAMES = {"current_service.html"}

BLOCK_RE = re.compile(
    r'\n+(?:###\s+(?:Examples|Exemplos|Ejemplos)[^\n]*(?:\n+(?!<div class="ginga-playground-container">)[^\n]+)?|Explore [^\n]+:)\n+<div class="ginga-playground-container">.*?</div>(?:\n+|$)',
    re.S,
)
H1_RE = re.compile(r"(^# [^\n]+\n)", re.M)
FIRST_H3_RE = re.compile(r"^###\s+", re.M)
TAG_RE = re.compile(r"&lt;([A-Za-z0-9]+)&gt;")


def has_ginga_org_tags(catalog_data):
    if not isinstance(catalog_data, dict):
        return False
    examples = catalog_data.get("examples", {})
    if not isinstance(examples, dict):
        return False
    return any(
        isinstance(entry, dict) and bool(entry.get("ginga.org.br"))
        for entry in examples.values()
    )


def load_catalog(catalog_url=DEFAULT_CATALOG_URL, local_catalog=DEFAULT_LOCAL_CATALOG):
    local_path = Path(local_catalog) if local_catalog else None
    if (
        catalog_url == DEFAULT_CATALOG_URL
        and local_path
        and local_path.is_file()
    ):
        return json.loads(local_path.read_text(encoding="utf-8"))

    if catalog_url:
        try:
            req = urllib.request.Request(
                catalog_url, headers={"User-Agent": "ginga.org.br-build"}
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                raw = resp.read().decode("utf-8")
            remote_data = json.loads(raw)
            if has_ginga_org_tags(remote_data) or not (
                local_path and local_path.is_file()
            ):
                return remote_data
        except Exception:
            if not (local_path and local_path.is_file()):
                raise

    if local_path and local_path.is_file():
        return json.loads(local_path.read_text(encoding="utf-8"))

    raise FileNotFoundError(
        f"Unable to load catalog from {catalog_url} or {local_catalog}"
    )


def is_priority_example(info):
    main_file = (info.get("mainFile") or "").strip().lstrip("/")
    return (
        info.get("category") == "ginga.org.br"
        or main_file.startswith("ginga.org.br/")
    )


def group_examples_by_element(catalog_data):
    raw_by_slug = {}
    canon_tag = {}
    examples = catalog_data.get("examples", {})
    if not isinstance(examples, dict):
        return {}, canon_tag

    for info in examples.values():
        if not isinstance(info, dict):
            continue
        tags = info.get("ginga.org.br") or []
        main_file = (info.get("mainFile") or "").strip()
        if not tags or not main_file:
            continue
        rank = 0 if is_priority_example(info) else 1
        for raw_tag in tags:
            tag_str = str(raw_tag).strip()
            if not tag_str:
                continue
            slug = tag_str.lower()
            canon_tag.setdefault(slug, tag_str)
            raw_by_slug.setdefault(slug, []).append((rank, main_file))

    by_slug = {
        slug: [mf for _, mf in sorted(items, key=lambda pair: pair[0])]
        for slug, items in raw_by_slug.items()
    }
    return by_slug, canon_tag


JSON5_IDENT_RE = re.compile(r"^[A-Za-z_$][A-Za-z0-9_$]*$")


def format_json5_string(value):
    escaped = value.replace("\\", "\\\\").replace("'", "\\'")
    return f"'{escaped}'"


def format_json5_value(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, str):
        return format_json5_string(value)
    if isinstance(value, list):
        return "[" + ",".join(format_json5_value(item) for item in value) + "]"
    if isinstance(value, dict):
        items = []
        for k, v in value.items():
            key_str = k if JSON5_IDENT_RE.match(k) else format_json5_string(k)
            items.append(f"{key_str}:{format_json5_value(v)}")
        return "{" + ",".join(items) + "}"
    return format_json5_string(str(value))


def build_playground_url(
    app_url,
    playground_base=PLAYGROUND_BASE_URL,
    controls=EMBED_CONTROLS_MODE,
    extra_query="",
):
    cfg = {}
    if controls and controls != "full":
        cfg["controls"] = controls
    if extra_query:
        for key, values in urllib.parse.parse_qs(extra_query).items():
            if not values:
                continue
            cfg[key] = values[0] if len(values) == 1 else values
    if cfg:
        cfg["app"] = app_url
        return f"{playground_base}?config={format_json5_value(cfg)}"
    return f"{playground_base}?app={app_url}"


def build_tabs(main_files, examples_base=EXAMPLES_BASE_URL, playground_base=PLAYGROUND_BASE_URL):
    file_parts = [mf.partition("?")[0].lstrip("/") for mf in main_files]
    tabs = []
    for mf, fp in zip(main_files, file_parts):
        _, _, query = mf.partition("?")
        app_url = f"{examples_base}/{fp}"
        pg_url = build_playground_url(
            app_url,
            playground_base=playground_base,
            extra_query=query,
        )
        bn = os.path.basename(fp)
        is_dup = sum(1 for item in file_parts if os.path.basename(item) == bn) > 1
        label = fp if (bn in ("main.ncl", "main.ncl360", "main.html") or is_dup) else bn
        tabs.append((label, pg_url))
    return tabs


def render_handbook_examples_block(heading, intro, tabs, aria_label):
    buttons = "\n".join(
        f'  <button type="button" class="ginga-playground-tab" role="tab" '
        f'aria-selected="{"true" if idx == 0 else "false"}" '
        f'data-playground-src="{url}">{label}</button>'
        for idx, (label, url) in enumerate(tabs)
    )
    first_url = tabs[0][1]
    return (
        f"{heading}\n\n"
        f"{intro}\n\n"
        f'<div class="ginga-playground-container">\n\n'
        f'<nav class="ginga-playground-tabs" role="tablist" aria-label="{aria_label}">\n'
        f"{buttons}\n"
        f"</nav>\n\n"
        f"<iframe\n"
        f'  class="ginga-playground"\n'
        f'  src="{first_url}"\n'
        f'  loading="lazy"\n'
        f'  allow="autoplay; fullscreen">\n'
        f"</iframe>\n\n"
        f"</div>"
    )


def render_playground_block(tag_name, tabs, one_tpl, many_tpl, aria_label):
    intro = (many_tpl if len(tabs) > 1 else one_tpl).format(tag=tag_name)
    buttons = "\n".join(
        f'  <button type="button" class="ginga-playground-tab" role="tab" '
        f'aria-selected="{"true" if idx == 0 else "false"}" '
        f'data-playground-src="{url}">{label}</button>'
        for idx, (label, url) in enumerate(tabs)
    )
    first_url = tabs[0][1]
    return (
        f"\n{intro}\n\n"
        f'<div class="ginga-playground-container">\n\n'
        f'<nav class="ginga-playground-tabs" role="tablist" aria-label="{aria_label}">\n'
        f"{buttons}\n"
        f"</nav>\n\n"
        f"<iframe\n"
        f'  class="ginga-playground"\n'
        f'  src="{first_url}"\n'
        f'  loading="lazy"\n'
        f'  allow="autoplay; fullscreen">\n'
        f"</iframe>\n\n"
        f"</div>\n\n"
    )


def sync_handbook_playgrounds(catalog_data, docs_dir=DEFAULT_DOCS_DIR):
    docs_root = Path(docs_dir)
    by_slug, canon_tag = group_examples_by_element(catalog_data)
    updated = 0

    for lang, (one_tpl, many_tpl, aria_label) in I18N.items():
        handbook_dir = docs_root / lang / "gingancl" / "handbook"
        if not handbook_dir.is_dir():
            continue
        for md_path in sorted(handbook_dir.glob("*.md")):
            if md_path.name in NON_ELEMENT_FILES:
                continue
            slug = md_path.stem.lower()
            main_files = [] if slug in ELEMENTS_WITHOUT_PLAYGROUND else by_slug.get(slug, [])
            text = md_path.read_text(encoding="utf-8")
            cleaned = BLOCK_RE.sub("\n\n", text)

            if not main_files:
                if cleaned != text:
                    md_path.write_text(cleaned, encoding="utf-8")
                    updated += 1
                continue

            m_h1 = H1_RE.search(cleaned)
            if not m_h1:
                continue

            m_tag = TAG_RE.search(cleaned)
            tag_name = m_tag.group(1) if m_tag else canon_tag.get(slug, slug)
            tabs = build_tabs(main_files)
            intro = HANDBOOK_EXAMPLE_DESCRIPTIONS.get(slug, {}).get(lang) or (
                (many_tpl if len(tabs) > 1 else one_tpl).format(tag=tag_name)
            )
            widget = render_handbook_examples_block(
                EXAMPLES_HEADING[lang], intro, tabs, aria_label
            )

            m_h3 = FIRST_H3_RE.search(cleaned)
            if m_h3:
                before = cleaned[: m_h3.start()].rstrip("\n")
                after = cleaned[m_h3.start() :]
                new_text = f"{before}\n\n{widget}\n\n{after}"
            else:
                before = cleaned.rstrip("\n")
                new_text = f"{before}\n\n{widget}\n"
            if new_text != text:
                md_path.write_text(new_text, encoding="utf-8")
                updated += 1

        ncl_overview_path = docs_root / lang / "gingancl" / "index.md"
        if ncl_overview_path.is_file():
            media_files = by_slug.get("media", [])
            ncl_text = ncl_overview_path.read_text(encoding="utf-8")
            ncl_cleaned = BLOCK_RE.sub("\n\n", ncl_text)
            if not media_files:
                if ncl_cleaned != ncl_text:
                    ncl_overview_path.write_text(ncl_cleaned, encoding="utf-8")
                    updated += 1
            else:
                m_h1 = H1_RE.search(ncl_cleaned)
                if m_h1:
                    n_one, n_many, n_aria = NCL_OVERVIEW_I18N[lang]
                    tabs = build_tabs(media_files)
                    widget = render_playground_block(
                        "Ginga-NCL", tabs, n_one, n_many, n_aria
                    )
                    pos = m_h1.end()
                    rest = ncl_cleaned[pos:].lstrip("\n")
                    new_ncl_text = ncl_cleaned[:pos] + widget + rest
                    if new_ncl_text != ncl_text:
                        ncl_overview_path.write_text(new_ncl_text, encoding="utf-8")
                        updated += 1

        all_html_files = by_slug.get("html", [])
        html_overview_files = [
            mf for mf in all_html_files
            if os.path.basename(mf.partition("?")[0]) not in CCWS_EXAMPLE_NAMES
        ]
        ccws_files = [
            mf for mf in all_html_files
            if os.path.basename(mf.partition("?")[0]) in CCWS_EXAMPLE_NAMES
        ]

        for target_path, target_files, target_i18n, target_label in (
            (docs_root / lang / "gingahtml5" / "index.md", html_overview_files, HTML_I18N[lang], "Ginga-HTML5"),
            (docs_root / lang / "gingahtml5" / "ccws.md", ccws_files, CCWS_I18N[lang], "Ginga-CC WebServices"),
        ):
            if target_path.is_file():
                page_text = target_path.read_text(encoding="utf-8")
                page_cleaned = BLOCK_RE.sub("\n\n", page_text)
                if not target_files:
                    if page_cleaned != page_text:
                        target_path.write_text(page_cleaned, encoding="utf-8")
                        updated += 1
                else:
                    m_h1 = H1_RE.search(page_cleaned)
                    if m_h1:
                        t_one, t_many, t_aria = target_i18n
                        tabs = build_tabs(target_files)
                        widget = render_playground_block(
                            target_label, tabs, t_one, t_many, t_aria
                        )
                        pos = m_h1.end()
                        rest = page_cleaned[pos:].lstrip("\n")
                        new_page_text = page_cleaned[:pos] + widget + rest
                        if new_page_text != page_text:
                            target_path.write_text(new_page_text, encoding="utf-8")
                            updated += 1

    return updated


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalog-url", default=DEFAULT_CATALOG_URL)
    parser.add_argument("--local-catalog", default=str(DEFAULT_LOCAL_CATALOG))
    parser.add_argument("--docs-dir", default=str(DEFAULT_DOCS_DIR))
    args = parser.parse_args(argv)

    catalog_data = load_catalog(args.catalog_url, args.local_catalog)
    updated = sync_handbook_playgrounds(catalog_data, args.docs_dir)
    print(f"Updated {updated} handbook files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
