"""Erzeugt Daten-CSVs, TMDL-Tabellen und PBIR-Visuals für den SpesenSnap-Power-BI-Bericht."""
import csv, json, os, sys, uuid
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

RAW = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
BER = ZoneInfo("Europe/Berlin")
PSEUDO = {"noah.kranich@uni-a.de": "Noah Kranich"}


def person(s):
    if not s:
        return ""
    for k, v in PSEUDO.items():
        s = s.replace(k, v)
    return s


def local(ts):
    if not ts:
        return ""
    return datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(BER).strftime("%Y-%m-%d %H:%M:%S")


def w(path, text):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def wcsv(path, header, rows):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="") as f:
        cw = csv.writer(f)
        cw.writerow(header)
        cw.writerows(rows)


# ---------- Daten ----------
wcsv("data/belege.csv",
     ["Belegnummer", "Belegdatum", "Haendler", "Kategorie", "Bruttobetrag", "MwSt", "Status", "KI-Status", "Zahlungsart", "Eingereicht am", "Entschieden am", "Antragsteller"],
     [[b["nr"], b["datum"], b["h"], b["kat"] or "", b["brutto"], "" if b["mwst"] is None else b["mwst"], b["status"], b["ki"], b["zahl"], local(b["ein"]), local(b["ent"]), person(b["antr"])] for b in RAW["b"]])
wcsv("data/kategorien.csv", ["Kategorie", "Sachkonto"], [[k["n"], k["s"]] for k in RAW["k"]])
wcsv("data/verlauf.csv", ["Belegnummer", "Status", "Zeitpunkt", "Akteur"], [[v[0], v[1], local(v[2]), person(v[3])] for v in RAW["v"]])

# ---------- Semantisches Modell (TMDL) ----------
def lt():
    lt.n += 1
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "ssn-" + str(lt.n)))
lt.n = 0

def col(name, dtype, fmt=None, summarize="none", sort_by=None):
    s = f"\tcolumn '{name}'\n\t\tdataType: {dtype}\n"
    if fmt:
        s += f"\t\tformatString: {fmt}\n"
    s += f"\t\tlineageTag: {lt()}\n\t\tsummarizeBy: {summarize}\n\t\tsourceColumn: {name}\n"
    s += "\n\t\tannotation SummarizationSetBy = Automatic\n\n"
    return s

def measure(name, expr, fmt, folder=None, desc=None):
    s = ""
    if desc:
        s += f"\t/// {desc}\n"
    s += f"\tmeasure '{name}' = {expr}\n\t\tformatString: {fmt}\n"
    if folder:
        s += f"\t\tdisplayFolder: {folder}\n"
    s += f"\t\tlineageTag: {lt()}\n\n"
    return s

def m_csv(file, types):
    t = ", ".join(f'{{"{c}", {ty}}}' for c, ty in types)
    return (
        "\t\tsource =\n"
        "\t\t\t\tlet\n"
        f'\t\t\t\t    Quelle = Csv.Document(File.Contents(DatenOrdner & "{file}"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),\n'
        "\t\t\t\t    Kopf = Table.PromoteHeaders(Quelle, [PromoteAllScalars=true]),\n"
        f'\t\t\t\t    Typen = Table.TransformColumnTypes(Kopf, {{{t}}}, "en-US")\n'
        "\t\t\t\tin\n"
        "\t\t\t\t    Typen\n"
    )

CUR = '#,##0.00 "€";-#,##0.00 "€";#,##0.00 "€"'
DT = '"dd.MM.yyyy HH:mm"'

belege = "table Belege\n\tlineageTag: " + lt() + "\n\n"
belege += measure("Genehmigte Ausgaben", 'CALCULATE(SUM(Belege[Bruttobetrag]), Belege[Status] IN {"Genehmigt", "Ausgezahlt"})', CUR, "Kennzahlen", "Summe der genehmigten und ausgezahlten Belege")
belege += measure("Anzahl Belege", "COUNTROWS(Belege)", "0", "Kennzahlen")
belege += measure("Offene Freigaben", 'CALCULATE(COUNTROWS(Belege), Belege[Status] = "Eingereicht") + 0', "0", "Kennzahlen", "Belege, die auf eine Entscheidung warten")
belege += measure("Ablehnungsquote", 'DIVIDE(CALCULATE(COUNTROWS(Belege), Belege[Status] = "Abgelehnt"), CALCULATE(COUNTROWS(Belege), Belege[Status] IN {"Genehmigt", "Ausgezahlt", "Abgelehnt"}))', "0 %", "Kennzahlen", "Abgelehnt geteilt durch alle entschiedenen Belege")
belege += measure("Ø Durchlaufzeit (Std.)", "AVERAGEX(FILTER(Belege, NOT ISBLANK(Belege[Eingereicht am]) && NOT ISBLANK(Belege[Entschieden am])), (Belege[Entschieden am] - Belege[Eingereicht am]) * 24)", "0.0", "Kennzahlen", "Stunden vom Einreichen bis zur Entscheidung")
belege += measure("KI-Erkennungsquote", 'DIVIDE(CALCULATE(COUNTROWS(Belege), Belege[KI-Status] = "Erkannt"), CALCULATE(COUNTROWS(Belege), Belege[KI-Status] IN {"Erkannt", "Fehlgeschlagen", "Manuell"}))', "0 %", "Kennzahlen", "Anteil Belege, bei denen die KI-Erkennung lief und Werte geliefert hat")
for c, d, f, s in [("Belegnummer", "string", None, "none"), ("Belegdatum", "dateTime", '"dd.MM.yyyy"', "none"), ("Haendler", "string", None, "none"), ("Kategorie", "string", None, "none"),
                   ("Bruttobetrag", "decimal", CUR, "sum"), ("MwSt", "decimal", CUR, "sum"), ("Status", "string", None, "none"), ("KI-Status", "string", None, "none"),
                   ("Zahlungsart", "string", None, "none"), ("Eingereicht am", "dateTime", DT, "none"), ("Entschieden am", "dateTime", DT, "none"), ("Antragsteller", "string", None, "none")]:
    belege += col(c, d, f, s)
belege += (
    "\tcolumn Monat = FORMAT(Belege[Belegdatum], \"yyyy-MM\")\n\t\tdataType: string\n\t\tlineageTag: " + lt() + "\n\t\tsummarizeBy: none\n\n"
    "\tpartition Belege = m\n\t\tmode: import\n" + m_csv("belege.csv", [
        ("Belegnummer", "type text"), ("Belegdatum", "type date"), ("Haendler", "type text"), ("Kategorie", "type text"), ("Bruttobetrag", "Currency.Type"),
        ("MwSt", "Currency.Type"), ("Status", "type text"), ("KI-Status", "type text"), ("Zahlungsart", "type text"), ("Eingereicht am", "type datetime"),
        ("Entschieden am", "type datetime"), ("Antragsteller", "type text")]) +
    "\n\tannotation PBI_ResultType = Table\n"
)
belege = belege.replace("dataType: decimal", "dataType: decimal")
w("SpesenSnap.SemanticModel/definition/tables/Belege.tmdl", belege)

kat = "table Kategorien\n\tlineageTag: " + lt() + "\n\n" + col("Kategorie", "string") + col("Sachkonto", "string")
kat += "\tpartition Kategorien = m\n\t\tmode: import\n" + m_csv("kategorien.csv", [("Kategorie", "type text"), ("Sachkonto", "type text")]) + "\n\tannotation PBI_ResultType = Table\n"
w("SpesenSnap.SemanticModel/definition/tables/Kategorien.tmdl", kat)

ver = "table Verlauf\n\tlineageTag: " + lt() + "\n\n"
ver += measure("Statuswechsel", "COUNTROWS(Verlauf)", "0")
ver += col("Belegnummer", "string") + col("Status", "string") + col("Zeitpunkt", "dateTime", DT) + col("Akteur", "string")
ver += "\tpartition Verlauf = m\n\t\tmode: import\n" + m_csv("verlauf.csv", [("Belegnummer", "type text"), ("Status", "type text"), ("Zeitpunkt", "type datetime"), ("Akteur", "type text")]) + "\n\tannotation PBI_ResultType = Table\n"
w("SpesenSnap.SemanticModel/definition/tables/Verlauf.tmdl", ver)

DATA_DIR = sys.argv[3]
w("SpesenSnap.SemanticModel/definition/expressions.tmdl",
  f'/// Ordner mit belege.csv, kategorien.csv und verlauf.csv (Export aus Dataverse). Nach dem Klonen anpassen.\n'
  f'expression DatenOrdner = "{DATA_DIR}" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]\n'
  f'\tlineageTag: {lt()}\n\n\tannotation PBI_ResultType = Text\n')

w("SpesenSnap.SemanticModel/definition/relationships.tmdl",
  f"relationship {uuid.uuid5(uuid.NAMESPACE_URL, 'rel-kat')}\n\tfromColumn: Belege.Kategorie\n\ttoColumn: Kategorien.Kategorie\n\n"
  f"relationship {uuid.uuid5(uuid.NAMESPACE_URL, 'rel-verlauf')}\n\tfromColumn: Verlauf.Belegnummer\n\ttoColumn: Belege.Belegnummer\n")

# ---------- Bericht (PBIR) ----------
PAGE = "2a2c5168b4c2190d7753"
VS = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.0.0/schema.json"


def fld(entity, prop, kind="Column"):
    return {kind: {"Expression": {"SourceRef": {"Entity": entity}}, "Property": prop}}


def proj(entity, prop, kind="Column"):
    return {"field": fld(entity, prop, kind), "queryRef": f"{entity}.{prop}", "nativeQueryRef": prop}


def lit(v):
    return {"expr": {"Literal": {"Value": v}}}


def title(text):
    return {"title": [{"properties": {"show": lit("true"), "text": lit(f"'{text}'")}}]}


def visual(name, x, y, wdt, hgt, vtype, query=None, objects=None, vco=None, z=0):
    v = {"visualType": vtype, "drillFilterOtherVisuals": True}
    if query:
        v["query"] = query
    if objects:
        v["objects"] = objects
    if vco:
        v["visualContainerObjects"] = vco
    w(f"SpesenSnap.Report/definition/pages/{PAGE}/visuals/{name}/visual.json", json.dumps(
        {"$schema": VS, "name": name, "position": {"x": x, "y": y, "z": z, "height": hgt, "width": wdt, "tabOrder": z}, "visual": v},
        ensure_ascii=False, indent=2))


visual("titel", 40, 16, 1500, 80, "textbox", objects={"general": [{"properties": {"paragraphs": [
    {"textRuns": [{"value": "SpesenSnap – Spesenauswertung", "textStyle": {"fontWeight": "bold", "fontSize": "24pt"}}]},
    {"textRuns": [{"value": "Testdaten aus Dataverse (Export 01.12.2026) · Genehmigte Ausgaben = Status Genehmigt oder Ausgezahlt", "textStyle": {"fontSize": "11pt", "color": "#605E5C"}}]}]}}]})

kpis = [("kpiSumme", "Genehmigte Ausgaben"), ("kpiOffen", "Offene Freigaben"), ("kpiDauer", "Ø Durchlaufzeit (Std.)"), ("kpiQuote", "Ablehnungsquote")]
for i, (n, m) in enumerate(kpis):
    visual(n, 40 + i * 465, 110, 445, 150, "card", z=i + 1,
           query={"queryState": {"Values": {"projections": [proj("Belege", m, "Measure")]}}},
           vco={"title": [{"properties": {"show": lit("false")}}], "border": [{"properties": {"show": lit("true"), "radius": lit("8D")}}]})

def bar(name, vtype, x, y, cat_entity, cat_prop, ttl, sort_measure=True, z=10):
    q = {"queryState": {"Category": {"projections": [proj(cat_entity, cat_prop)]},
                         "Y": {"projections": [proj("Belege", "Genehmigte Ausgaben", "Measure")]}}}
    if sort_measure:
        q["sortDefinition"] = {"sort": [{"field": fld("Belege", "Genehmigte Ausgaben", "Measure"), "direction": "Descending"}], "isDefaultSort": True}
    else:
        q["sortDefinition"] = {"sort": [{"field": fld(cat_entity, cat_prop), "direction": "Ascending"}], "isDefaultSort": True}
    visual(name, x, y, 910, 380, vtype, query=q, z=z,
           objects={"labels": [{"properties": {"show": lit("true")}}]},
           vco={**title(ttl), "border": [{"properties": {"show": lit("true"), "radius": lit("8D")}}]})

bar("kategorie", "clusteredBarChart", 40, 280, "Kategorien", "Kategorie", "Genehmigte Ausgaben nach Kategorie", z=10)
bar("monat", "clusteredColumnChart", 970, 280, "Belege", "Monat", "Genehmigte Ausgaben nach Belegmonat", sort_measure=False, z=11)
bar("haendler", "clusteredBarChart", 40, 680, "Belege", "Haendler", "Top-Händler", z=12)

visual("tabelle", 970, 680, 910, 380, "tableEx", z=13,
       query={"queryState": {"Values": {"projections": [proj("Belege", c) for c in ["Belegnummer", "Belegdatum", "Haendler", "Kategorie", "Status"]] +
                                         [{"field": {"Aggregation": {"Expression": {"Column": {"Expression": {"SourceRef": {"Entity": "Belege"}}, "Property": "Bruttobetrag"}}, "Function": 0}},
                                           "queryRef": "Sum(Belege.Bruttobetrag)", "nativeQueryRef": "Bruttobetrag"}]}},
              "sortDefinition": {"sort": [{"field": fld("Belege", "Belegnummer"), "direction": "Descending"}], "isDefaultSort": True}},
       vco={**title("Alle Belege"), "border": [{"properties": {"show": lit("true"), "radius": lit("8D")}}]})

print("ok")
