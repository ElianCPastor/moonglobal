#!/usr/bin/env python3
"""Genera las páginas de guía del sitio (una carpeta por página, con index.html).

Uso:  python3 tools/build_pages.py
Edita el texto en PAGES y vuelve a ejecutar; no edites los index.html a mano.
Las cifras de tributos y umbrales son las de SUNAT a la fecha de UPDATED:
revísalas antes de cambiar esa fecha.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://moonglobalpe.com"
ASSET_VERSION = "7"
UPDATED_ISO = "2026-12-01"
UPDATED_TEXT = "diciembre de 2026"
WHATSAPP = "51927349567"


@dataclass(frozen=True)
class Page:
    slug: str
    nav: str  # nombre corto para enlaces
    title: str  # <title>
    description: str
    h1: str
    lead: str
    image: str
    image_alt: str
    image_size: tuple[int, int]
    body: str
    wa_text: str


CHINA = Page(
    slug="importar-desde-china",
    nav="Importar desde China",
    title="Importar de China a Perú: pasos, costos e impuestos | Moon Global",
    description=(
        "Guía para importar de China a Perú: pasos en orden, documentos que pide la aduana, "
        "qué costos tendrás, impuestos y cuánto demora por mar y por avión."
    ),
    h1="Cómo importar de China a Perú",
    lead=(
        "Para importar de China a Perú necesitas tres cosas: un proveedor que te entregue factura "
        "comercial y lista de empaque, un transporte por mar o por avión hasta el Callao, y un "
        "despacho de aduana donde pagas los impuestos. Por mar el viaje suele tomar entre 30 y 45 "
        "días; por avión, alrededor de una semana."
    ),
    image="mapa-rutas-v3.webp",
    image_alt="Mapa con las rutas marítimas de Asia, India y Europa hacia el puerto del Callao",
    image_size=(1376, 768),
    wa_text="Hola Moon Global, quiero importar desde China",
    body="""
<h2>Los pasos, en orden</h2>
<ol>
  <li><strong>Pide una proforma a tu proveedor.</strong> Debe decir el producto, la cantidad, el precio y el Incoterm: con EXW recoges la mercancía en la fábrica; con FOB el proveedor la deja en el puerto de salida.</li>
  <li><strong>Revisa si tu producto necesita permiso.</strong> Alimentos, cosméticos y juguetes pasan por DIGESA; equipos con wifi, bluetooth o radio, por el MTC; productos agrícolas, por SENASA. El permiso se tramita antes de embarcar.</li>
  <li><strong>Elige el transporte.</strong> Si tu carga no llena un contenedor, va como <a href="/carga-consolidada-lcl/">carga consolidada (LCL)</a>. Si es un pedido grande, en <a href="/contenedor-completo-fcl/">contenedor completo (FCL)</a>. Si es urgente o pequeña y de valor, por <a href="/carga-aerea/">carga aérea</a>.</li>
  <li><strong>Paga al proveedor y coordina el recojo.</strong> Guarda el comprobante de la transferencia: la aduana puede pedirlo para sustentar el valor.</li>
  <li><strong>Embarque.</strong> Recibes el conocimiento de embarque (B/L) si va por mar, o la guía aérea si va por avión. Es el documento que prueba que la carga es tuya.</li>
  <li><strong>Aduana.</strong> Se presenta la declaración ante la SUNAT y pagas los tributos. Puede hacerse antes de que llegue la nave, para retirar la carga más rápido.</li>
  <li><strong>Entrega.</strong> La carga sale del puerto o del almacén y llega a tu local, en Lima o en provincias.</li>
</ol>

<h2>Documentos que te pedirá la aduana</h2>
<ul>
  <li>Factura comercial del proveedor.</li>
  <li>Lista de empaque (packing list), con bultos, pesos y medidas.</li>
  <li>Conocimiento de embarque (B/L) o guía aérea.</li>
  <li>Certificado de origen, si quieres aprovechar el tratado de libre comercio entre Perú y China.</li>
  <li>Póliza de seguro, si aseguraste la carga.</li>
  <li>Permiso de la entidad que corresponda, si la mercancía es restringida.</li>
</ul>

<h2>Qué costos vas a tener</h2>
<p>El precio del producto es solo una parte. Una importación suma cinco bloques:</p>
<div class="guide__table">
<table>
  <thead><tr><th scope="col">Costo</th><th scope="col">Qué cubre</th></tr></thead>
  <tbody>
    <tr><th scope="row">Flete internacional</th><td>El viaje desde el puerto o aeropuerto de origen hasta el Callao.</td></tr>
    <tr><th scope="row">Gastos en destino</th><td>Puerto, almacén y, en carga consolidada, la separación de tu carga del resto.</td></tr>
    <tr><th scope="row">Agenciamiento de aduana</th><td>El trámite del despacho ante la SUNAT.</td></tr>
    <tr><th scope="row">Impuestos</th><td>Arancel, IGV e IPM, y la percepción del IGV.</td></tr>
    <tr><th scope="row">Transporte local</th><td>Del puerto o almacén a tu puerta.</td></tr>
  </tbody>
</table>
</div>
<p>Con el <a href="/cotizador.html">cotizador</a> obtienes un rango aproximado en dos minutos, sin registrarte.</p>

<h2>Impuestos de importación</h2>
<p>Los tributos se calculan sobre el valor CIF: el precio de la mercancía más el flete y el seguro. El arancel es de 0 %, 4 %, 6 % u 11 % según el producto, y encima se paga 18 % de IGV e IPM. Con el certificado de origen del tratado Perú–China, muchos productos pagan 0 % de arancel. El detalle, con un ejemplo, está en <a href="/agenciamiento-de-aduanas/">aduana e impuestos de importación</a>.</p>

<h2>¿Puedo importar como persona natural?</h2>
<p>Sí. Para importar con fines comerciales necesitas RUC. Sin RUC, la SUNAT permite a una persona natural hasta tres importaciones ocasionales al año, de hasta USD 1,000 cada una. Y si el valor FOB de tu envío no pasa de USD 2,000, puedes usar el despacho simplificado, que no exige agente de aduana.</p>

<h2>Cómo te acompañamos</h2>
<p>Recogemos tu carga en China, la traemos al Perú, coordinamos la aduana y la entregamos en tu puerta. Durante el viaje ves dónde está con Moon Track. Si es tu primera importación, escríbenos con lo que quieres traer y te decimos qué necesitas antes de que pagues nada al proveedor.</p>

<h2>Preguntas frecuentes</h2>
<h3>¿Cuánto demora una importación desde China?</h3>
<p>Por mar, el tránsito de puerto a puerto suele ser de 30 a 45 días, según el puerto de salida y si hay transbordo. A eso se suman unos días para el recojo en origen y el despacho en Perú. Por avión, el total ronda una semana.</p>
<h3>¿Hay un mínimo para importar por mar?</h3>
<p>No hay un volumen mínimo, pero en carga consolidada se factura como mínimo un metro cúbico. Para cargas muy pequeñas conviene comparar con el avión.</p>
<h3>¿De qué puertos de China sale la carga?</h3>
<p>Los más usados hacia el Callao son Shanghái, Ningbo, Shenzhen y Qingdao. Se elige el más cercano a la fábrica.</p>
""",
)

LCL = Page(
    slug="carga-consolidada-lcl",
    nav="Carga consolidada (LCL)",
    title="Carga consolidada (LCL) a Perú: cómo funciona y cómo se cobra | Moon Global",
    description=(
        "Qué es la carga consolidada o LCL, cómo se calcula el flete por metro cúbico o tonelada, "
        "cuándo conviene frente al contenedor completo y qué pasa con tu carga hasta el Callao."
    ),
    h1="Carga consolidada (LCL) a Perú",
    lead=(
        "La carga consolidada, o LCL, es la forma de importar por mar cuando tu mercancía no llena "
        "un contenedor: lo compartes con otros importadores y pagas solo por el espacio que ocupas, "
        "medido en metros cúbicos o en toneladas."
    ),
    image="svc-lcl.webp",
    image_alt="Almacén con cargas de varios importadores listas para consolidarse en un contenedor",
    image_size=(800, 447),
    wa_text="Hola Moon Global, quiero cotizar una carga consolidada (LCL)",
    body="""
<h2>Cómo se cobra</h2>
<p>El flete se cobra por «peso o medida»: se compara el volumen en metros cúbicos con el peso en toneladas y se factura el número mayor, con un mínimo de 1 m³.</p>
<ul>
  <li>Una carga de 2.5 m³ que pesa 400 kg se cobra como 2.5.</li>
  <li>Una carga de 1 m³ que pesa 1,800 kg se cobra como 1.8.</li>
</ul>
<p>Para saber tu volumen, multiplica largo × ancho × alto de cada bulto, en metros, y suma todos los bultos. Una caja de 60 × 50 × 40 cm ocupa 0.12 m³; diez cajas iguales, 1.2 m³.</p>

<h2>Cuándo conviene</h2>
<p>El LCL conviene para cargas pequeñas y medianas. A partir de unos 12 a 15 m³ vale la pena comparar con un <a href="/contenedor-completo-fcl/">contenedor completo de 20 pies</a>: el flete por metro cúbico deja de compensar y los gastos en destino del contenedor propio suelen ser menores. Si tu carga pesa poco, es de valor y tienes prisa, compara con la <a href="/carga-aerea/">carga aérea</a>.</p>

<h2>Qué pasa con tu carga</h2>
<ol>
  <li>Se recoge en la fábrica o el proveedor la entrega en un almacén del puerto de origen.</li>
  <li>Allí se junta con la carga de otros importadores y se llena el contenedor.</li>
  <li>El contenedor viaja al Callao.</li>
  <li>En un almacén del Callao se abre y cada carga se separa. A esto se le llama desconsolidación.</li>
  <li>Se hace el despacho de aduana y tu carga sale hacia tu local.</li>
</ol>
<p>Juntar y separar la carga añade unos días frente a un contenedor completo.</p>

<h2>Gastos en destino</h2>
<p>Además del flete, una carga consolidada paga en el Callao la desconsolidación, el almacenaje y el visto bueno del documento de embarque. Pide siempre la cotización con esos conceptos incluidos, para comparar precios completos.</p>

<h2>Cómo preparar la carga</h2>
<ul>
  <li>Embalaje firme: tu carga viaja junto a la de otros y se manipula varias veces.</li>
  <li>Bultos marcados con tu nombre o una referencia, y numerados (1 de 10, 2 de 10…).</li>
  <li>Lista de empaque con el peso y las medidas reales de cada bulto. Si no coinciden, el almacén vuelve a medir y cobra lo que mida.</li>
</ul>

<h2>Preguntas frecuentes</h2>
<h3>¿El LCL es más lento que un contenedor completo?</h3>
<p>Un poco. El viaje por mar es el mismo, pero hay que esperar a que el contenedor se llene en origen y a que se separe la carga en destino.</p>
<h3>¿Puedo mandar una sola caja?</h3>
<p>Sí, pero pagarás el mínimo de 1 m³ aunque ocupe menos. Para una sola caja suele salir mejor el avión.</p>
<h3>¿Qué impuestos pago?</h3>
<p>Los mismos que en cualquier importación: arancel, IGV e IPM sobre el valor CIF. Están explicados en <a href="/agenciamiento-de-aduanas/">aduana e impuestos de importación</a>.</p>
""",
)

FCL = Page(
    slug="contenedor-completo-fcl",
    nav="Contenedor completo (FCL)",
    title="Contenedor completo (FCL) a Perú: medidas, capacidad y costos | Moon Global",
    description=(
        "Cuándo conviene un contenedor completo, cuánto cabe en uno de 20 y de 40 pies, cómo es "
        "el proceso de la fábrica al Callao y qué costos vigilar, como la sobrestadía."
    ),
    h1="Contenedor completo (FCL) a Perú",
    lead=(
        "En un envío FCL el contenedor es solo para ti: se llena y se precinta en la fábrica y no "
        "se abre hasta llegar al Perú. Pagas una tarifa fija por contenedor, no por metro cúbico, "
        "y conviene a partir de unos 12 a 15 m³ de carga."
    ),
    image="svc-fcl.webp",
    image_alt="Grúa de puerto levantando un contenedor al atardecer",
    image_size=(800, 447),
    wa_text="Hola Moon Global, quiero cotizar un contenedor completo (FCL)",
    body="""
<h2>Cuánto cabe en cada contenedor</h2>
<div class="guide__table">
<table>
  <thead><tr><th scope="col">Contenedor</th><th scope="col">Volumen interior</th><th scope="col">Volumen útil habitual</th></tr></thead>
  <tbody>
    <tr><th scope="row">20 pies estándar</th><td>33 m³</td><td>unos 28 m³</td></tr>
    <tr><th scope="row">40 pies estándar</th><td>67 m³</td><td>unos 58 m³</td></tr>
    <tr><th scope="row">40 pies High Cube</th><td>76 m³</td><td>unos 68 m³</td></tr>
  </tbody>
</table>
</div>
<p>El volumen útil es menor que el interior porque las cajas y pallets nunca encajan perfectamente. El peso máximo lo fijan la naviera y los límites de carretera: si tu carga pasa de 20 toneladas, avísanos antes de cargar.</p>

<h2>Cuándo conviene</h2>
<ul>
  <li>Tu carga pasa de 12 a 15 m³: el flete fijo suele salir mejor que pagar por metro cúbico en <a href="/carga-consolidada-lcl/">carga consolidada</a>.</li>
  <li>La mercancía es frágil o de valor y prefieres que nadie más la manipule.</li>
  <li>Necesitas el menor tiempo posible por mar: no hay que esperar a juntar ni a separar carga.</li>
</ul>

<h2>El proceso, de la fábrica a tu puerta</h2>
<ol>
  <li>Se reserva espacio en la nave y se envía un contenedor vacío a la fábrica.</li>
  <li>La fábrica lo carga y se cierra con un precinto numerado.</li>
  <li>El contenedor entra al puerto de origen y se embarca.</li>
  <li>Llega al Callao y se hace el despacho de aduana.</li>
  <li>Un camión lo lleva a tu local, se descarga y el contenedor vacío se devuelve a la naviera.</li>
</ol>

<h2>Costos que conviene vigilar</h2>
<p>La naviera da un número de días libres para retirar el contenedor del puerto y devolverlo vacío. Pasado ese plazo cobra sobrestadía por cada día. Por eso importa tener los documentos completos antes de que llegue la nave y hacer el despacho de aduana por adelantado.</p>
<p>Pregunta también por los gastos en destino: visto bueno, gastos portuarios y devolución del vacío. Una cotización completa los incluye.</p>

<h2>Preguntas frecuentes</h2>
<h3>¿Puedo llenar el contenedor con productos de varios proveedores?</h3>
<p>Sí, si las cargas se juntan en un mismo punto antes de llenarlo. Cada proveedor emite su factura y su lista de empaque.</p>
<h3>¿20 o 40 pies?</h3>
<p>Depende del volumen, no del peso: el de 40 pies lleva el doble de volumen, pero casi el mismo peso. Carga pesada y compacta va en 20; carga voluminosa y ligera, en 40.</p>
<h3>¿Qué impuestos pago?</h3>
<p>Arancel, IGV e IPM sobre el valor CIF, igual que en cualquier importación. El cálculo está en <a href="/agenciamiento-de-aduanas/">aduana e impuestos de importación</a>.</p>
""",
)

AIR = Page(
    slug="carga-aerea",
    nav="Carga aérea",
    title="Carga aérea a Perú: tiempos, peso cobrable y cuándo conviene | Moon Global",
    description=(
        "Cómo funciona la carga aérea a Perú: cuánto demora, cómo se calcula el peso cobrable, "
        "qué mercancías tienen restricciones y cuándo conviene frente al barco."
    ),
    h1="Carga aérea a Perú",
    lead=(
        "La carga aérea trae tu mercancía al Perú en días en lugar de semanas: desde China, India "
        "o Europa suele tardar alrededor de una semana de puerta a puerta. Se cobra por kilo, "
        "tomando el mayor entre el peso real y el peso volumétrico."
    ),
    image="svc-aereo.webp",
    image_alt="Avión de carga con la compuerta abierta y personal de pista delante",
    image_size=(800, 447),
    wa_text="Hola Moon Global, quiero cotizar una carga aérea",
    body="""
<h2>Cómo se calcula el peso cobrable</h2>
<p>Un avión se llena antes por volumen que por peso, así que la aerolínea compara dos números y cobra el mayor:</p>
<ul>
  <li><strong>Peso real:</strong> lo que marca la balanza.</li>
  <li><strong>Peso volumétrico:</strong> largo × ancho × alto en centímetros, dividido entre 6,000. Equivale a 167 kg por cada metro cúbico.</li>
</ul>
<p>Una caja de 100 × 80 × 60 cm que pesa 35 kg tiene un peso volumétrico de 80 kg: se cobran 80 kg. Si esa misma caja pesara 120 kg, se cobrarían 120.</p>

<h2>Cuándo conviene</h2>
<ul>
  <li>La mercancía es urgente: una campaña, un repuesto, una reposición de stock.</li>
  <li>Es pequeña y de alto valor: electrónica, accesorios, muestras.</li>
  <li>Pesa poco. Por debajo de unos 150 a 200 kg, el avión suele competir con el mínimo de una <a href="/carga-consolidada-lcl/">carga consolidada por mar</a>.</li>
</ul>
<p>Para cargas pesadas o voluminosas, el barco cuesta varias veces menos por kilo.</p>

<h2>Mercancías con restricciones</h2>
<p>Baterías de litio, líquidos, aerosoles, imanes y productos químicos se consideran mercancía peligrosa en un avión. Pueden viajar, pero necesitan su hoja de seguridad (MSDS), un embalaje especial y la aprobación de la aerolínea. Avísalo desde la cotización: una carga mal declarada se queda en el aeropuerto de origen.</p>

<h2>La llegada al Perú</h2>
<p>La carga aérea internacional llega al aeropuerto Jorge Chávez, en el Callao. Allí pasa a un almacén, se hace el despacho de aduana y sale hacia tu local. Los impuestos son los mismos que por mar y se calculan sobre el valor CIF: están en <a href="/agenciamiento-de-aduanas/">aduana e impuestos de importación</a>.</p>

<h2>Preguntas frecuentes</h2>
<h3>¿Qué diferencia hay entre carga aérea y courier?</h3>
<p>El courier lleva paquetes pequeños de puerta a puerta con un trámite simplificado, para envíos de hasta USD 2,000; los de hasta USD 200 no pagan impuestos. La carga aérea no tiene ese tope de valor ni de peso y pasa por un despacho de aduana normal.</p>
<h3>¿Cuánto demora?</h3>
<p>El vuelo en sí toma de uno a tres días según las escalas. Con el recojo en origen, la espera de espacio y la aduana, lo habitual es alrededor de una semana.</p>
<h3>¿Hay un peso mínimo?</h3>
<p>Las aerolíneas cobran un mínimo por envío. Por eso un paquete de pocos kilos suele salir mejor por courier.</p>
""",
)

CUSTOMS = Page(
    slug="agenciamiento-de-aduanas",
    nav="Aduana e impuestos",
    title="Aduana e impuestos de importación en Perú: cuánto se paga | Moon Global",
    description=(
        "Cuánto se paga al importar a Perú: arancel de 0 % a 11 %, IGV e IPM de 18 % y percepción "
        "del IGV, con un ejemplo de cálculo, los canales de control y cuándo necesitas agente."
    ),
    h1="Aduana e impuestos de importación en Perú",
    lead=(
        "Al importar a Perú pagas, sobre el valor CIF de tu mercancía, un arancel de 0 %, 4 %, 6 % "
        "u 11 % según el producto, más 18 % de IGV e IPM. La SUNAT cobra además una percepción del "
        "IGV, normalmente de 3.5 %, que una empresa puede usar después como crédito fiscal."
    ),
    image="svc-aduanas.webp",
    image_alt="Persona sellando documentos de importación en una oficina",
    image_size=(800, 447),
    wa_text="Hola Moon Global, tengo una consulta sobre aduana e impuestos",
    body="""
<h2>Qué es el valor CIF</h2>
<p>Es la base sobre la que se calculan los tributos: el precio de la mercancía (valor FOB), más el flete internacional, más el seguro. Si no contrataste seguro, la aduana aplica uno de referencia.</p>

<h2>Los tributos, uno por uno</h2>
<div class="guide__table">
<table>
  <thead><tr><th scope="col">Tributo</th><th scope="col">Tasa</th><th scope="col">Sobre qué se calcula</th></tr></thead>
  <tbody>
    <tr><th scope="row">Arancel (ad valorem)</th><td>0 %, 4 %, 6 % u 11 %</td><td>Valor CIF. Depende de la partida arancelaria del producto.</td></tr>
    <tr><th scope="row">IGV</th><td>16 %</td><td>Valor CIF más el arancel.</td></tr>
    <tr><th scope="row">IPM</th><td>2 %</td><td>La misma base que el IGV.</td></tr>
    <tr><th scope="row">Percepción del IGV</th><td>3.5 %, 5 % o 10 %</td><td>Valor CIF más todos los tributos anteriores.</td></tr>
  </tbody>
</table>
</div>
<p>La percepción es de 3.5 % en el caso general, de 5 % para mercancía usada y de 10 % en la primera importación de una empresa o cuando su RUC tiene observaciones. No es un costo definitivo para quien declara IGV: se descuenta en la declaración mensual.</p>
<p>Algunos productos pagan además impuesto selectivo al consumo (ISC) o derechos antidumping. Son casos puntuales que se confirman con la partida arancelaria.</p>

<h2>Un ejemplo</h2>
<p>Una carga con valor CIF de USD 10,000 y arancel de 0 % paga:</p>
<ul>
  <li>IGV e IPM: 18 % de 10,000 = USD 1,800.</li>
  <li>Percepción: 3.5 % de 11,800 = USD 413.</li>
</ul>
<p>Total a pagar en aduana: USD 2,213. Con un arancel de 6 %, la misma carga pagaría USD 600 de arancel, USD 1,908 de IGV e IPM y USD 437.78 de percepción.</p>

<h2>Cómo pagar menos arancel</h2>
<p>Perú tiene tratados de libre comercio con China, la Unión Europea y Estados Unidos, entre otros. Si tu proveedor te entrega el certificado de origen que pide el tratado, muchos productos pagan 0 % de arancel. El certificado se pide antes del embarque y su clasificación debe coincidir con la que se declara en Perú.</p>

<h2>¿Cuándo necesitas agente de aduana?</h2>
<p>Si el valor FOB de tu envío no pasa de USD 2,000, puedes hacer tú mismo un despacho simplificado. Por encima de ese monto, el despacho se hace con una declaración aduanera de mercancías que firma un agente de aduana autorizado por la SUNAT.</p>

<h2>Los canales de control</h2>
<p>Al presentar la declaración, la SUNAT asigna uno de tres canales:</p>
<ul>
  <li><strong>Verde:</strong> la carga sale sin revisión.</li>
  <li><strong>Naranja:</strong> se revisan los documentos.</li>
  <li><strong>Rojo:</strong> se revisan los documentos y la mercancía.</li>
</ul>
<p>El canal no se elige. Lo que sí ayuda es que la factura, la lista de empaque y el documento de embarque digan exactamente lo mismo.</p>

<h2>Mercancías restringidas</h2>
<p>Algunos productos necesitan un permiso antes de embarcar: alimentos, cosméticos y juguetes (DIGESA), equipos de telecomunicaciones (MTC), productos agrícolas (SENASA), medicamentos y dispositivos médicos (DIGEMID). Sin el permiso, la carga se queda en el almacén y genera gastos.</p>

<h2>Cómo lo coordinamos</h2>
<p>Te pedimos los documentos, revisamos que coincidan, te decimos cuánto vas a pagar de tributos antes de que llegue la carga y coordinamos el despacho con el agente de aduana. Tú pagas los tributos directamente a la SUNAT.</p>

<h2>Preguntas frecuentes</h2>
<h3>¿Cómo sé qué arancel paga mi producto?</h3>
<p>Depende de su partida arancelaria, un código de diez dígitos. Dinos qué producto es y de qué material, y te indicamos la partida probable y su tasa.</p>
<h3>¿Puedo recuperar el IGV?</h3>
<p>Si tu empresa declara IGV, el que pagas al importar y la percepción son crédito fiscal. Una persona natural sin negocio no lo recupera.</p>
<h3>¿Cuánto demora el despacho?</h3>
<p>Con los documentos completos y canal verde, la carga puede salir el mismo día o al siguiente de su llegada. Los canales naranja y rojo añaden días.</p>
""",
)

PAGES: tuple[Page, ...] = (CHINA, LCL, FCL, AIR, CUSTOMS)


def footer_links() -> str:
    links = "".join(f'<a href="/{p.slug}/">{p.nav}</a>' for p in PAGES)
    return f'<nav class="footer__links" aria-label="Guías">{links}<a href="/cotizador.html">Cotizador</a></nav>'


def json_ld(page: Page) -> str:
    url = f"{SITE}/{page.slug}/"
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": page.h1,
                "description": page.description,
                "inLanguage": "es-PE",
                "dateModified": UPDATED_ISO,
                "image": f"{SITE}/assets/img/{page.image}",
                "mainEntityOfPage": url,
                "author": {"@id": f"{SITE}/#organization"},
                "publisher": {"@id": f"{SITE}/#organization"},
            },
            {
                "@type": "Organization",
                "@id": f"{SITE}/#organization",
                "name": "Moon Global",
                "legalName": "Moon Global Logistics S.A.C.",
                "url": f"{SITE}/",
                "logo": f"{SITE}/assets/img/logo-mark-144.png",
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": page.nav, "item": url},
                ],
            },
        ],
    }
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def render(page: Page) -> str:
    url = f"{SITE}/{page.slug}/"
    width, height = page.image_size
    others = "".join(
        f'<li><a href="/{p.slug}/">{p.nav}</a></li>' for p in PAGES if p.slug != page.slug
    )
    body = page.body.replace(" %", "&nbsp;%")
    lead = page.lead.replace(" %", "&nbsp;%")
    wa = f"https://wa.me/{WHATSAPP}?text=" + page.wa_text.replace(" ", "%20").replace(",", "%2C")
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{page.title}</title>
  <meta name="description" content="{page.description}" />
  <link rel="canonical" href="{url}" />
  <link rel="icon" type="image/png" href="/assets/img/logo-mark-144.png" />
  <meta property="og:title" content="{page.h1} — Moon Global" />
  <meta property="og:description" content="{page.description}" />
  <meta property="og:image" content="{SITE}/assets/img/og-moonglobal.jpg" />
  <meta property="og:url" content="{url}" />
  <meta property="og:type" content="article" />
  <meta property="og:locale" content="es_PE" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&family=Fraunces:ital,opsz,wght@1,9..144,300;1,9..144,400;1,9..144,500&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/css/style.css?v={ASSET_VERSION}" />
  <script type="application/ld+json">{json_ld(page)}</script>
</head>
<body>

  <a class="skip" href="#contenido">Saltar al contenido</a>

  <header class="nav is-scrolled" id="nav">
    <a class="nav__brand" href="/" aria-label="Moon Global, inicio">
      <span class="nav__logo"><img src="/assets/img/logo-mark-144.png" alt="" width="36" height="32" /></span>
      <span class="nav__name">MOON<em>GLOBAL</em></span>
    </a>
    <nav class="nav__links" aria-label="principal">
      <a href="/#pasos">Cómo funciona</a>
      <a href="/#servicios">Servicios</a>
      <a href="/cotizador.html">Cotizador</a>
      <a href="/#contacto" class="nav__cta">Escríbenos</a>
    </nav>
  </header>

  <main class="guide" id="contenido">
    <nav class="crumbs" aria-label="Ruta de la página"><a href="/">Inicio</a><span aria-hidden="true">/</span><span>{page.nav}</span></nav>
    <h1 class="guide__title">{page.h1}</h1>
    <p class="guide__lead">{lead}</p>
    <figure class="guide__img"><img src="/assets/img/{page.image}" alt="{page.image_alt}" width="{width}" height="{height}" fetchpriority="high" /></figure>
{body}
    <p class="guide__date">Actualizado en {UPDATED_TEXT}. Las tasas y los montos son los que publica la SUNAT; confírmalos antes de cerrar una compra.</p>

    <section class="guide__cta glass-card" aria-labelledby="cta-titulo">
      <h2 id="cta-titulo">¿Cuánto costaría traer tu carga?</h2>
      <p>Calcula un rango en dos minutos o cuéntanos qué quieres importar.</p>
      <div class="guide__actions">
        <a class="btn btn--solid" href="/cotizador.html">Abrir el cotizador</a>
        <a class="btn btn--wa" href="{wa}" target="_blank" rel="noopener">Escríbenos por WhatsApp</a>
      </div>
    </section>

    <nav class="guide__more" aria-labelledby="mas-titulo">
      <h2 id="mas-titulo">Sigue leyendo</h2>
      <ul>{others}</ul>
    </nav>
  </main>

  <footer class="footer">
    <div class="footer__brand">
      <span class="nav__logo"><img src="/assets/img/logo-mark-144.png" alt="" width="36" height="32" /></span>
      <span>MOON GLOBAL LOGISTICS S.A.C.</span>
    </div>
    {footer_links()}
    <div class="footer__meta">
      <span>Lima — Callao, Perú</span>
      <span>·</span>
      <a href="https://wa.me/{WHATSAPP}">+51 927 349 567</a>
      <span>·</span>
      <a href="mailto:operaciones@moonglobalpe.com">operaciones@moonglobalpe.com</a>
    </div>
    <p class="footer__moon">Guiados por la luna desde 2024 🌙</p>
  </footer>
</body>
</html>
"""


def sitemap() -> str:
    urls = [f"{SITE}/", f"{SITE}/cotizador.html"] + [f"{SITE}/{p.slug}/" for p in PAGES]
    rows = "".join(f"  <url><loc>{u}</loc><lastmod>{UPDATED_ISO}</lastmod></url>\n" for u in urls)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + "</urlset>\n"
    )


def main() -> None:
    for page in PAGES:
        target = ROOT / page.slug
        target.mkdir(exist_ok=True)
        (target / "index.html").write_text(render(page), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")


if __name__ == "__main__":
    main()
