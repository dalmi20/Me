"""Read-only profile of an AIMM ontology file: version, hash, size, indicators with measurement specifications,
signals, OWL 2 RL evidence rules (anonymous intersection ⊑ named class), document-type directions and gaps.
Usage: python ontology_profile.py <ontology.owl>"""
import hashlib
import sys
from collections import Counter

from rdflib import OWL, RDF, RDFS, Graph, Namespace, URIRef
from rdflib.namespace import SKOS

path = sys.argv[1]
g = Graph()
g.parse(path)
A = Namespace("https://w3id.org/aimm/ontology#")
loc = lambda u: str(u).rsplit("#", 1)[-1]

onto = next(g.subjects(RDF.type, OWL.Ontology), None)
print("file:", path)
print("sha256:", hashlib.sha256(open(path, "rb").read()).hexdigest()[:16])
print("versionInfo:", [str(v) for v in g.objects(onto, OWL.versionInfo)], "| versionIRI:", [str(v) for v in g.objects(onto, OWL.versionIRI)])
print("triples:", len(g), "| classes:", len(set(g.subjects(RDF.type, OWL.Class))),
      "| object properties:", len(set(g.subjects(RDF.type, OWL.ObjectProperty))),
      "| individuals:", len(set(g.subjects(RDF.type, OWL.NamedIndividual))))
inds = set(g.subjects(RDF.type, A.Indicator))
spec = sorted((i for i in inds if (i, A.hasMeasurementSpecification, None) in g), key=loc)
print(f"indicators: {len(inds)} | with measurement specification: {[loc(i) for i in spec]}")
print("evidence nature:", dict(Counter(loc(o) for o in g.objects(None, A.hasEvidenceNature))))
for i in spec:
    s = next(g.objects(i, A.hasMeasurementSpecification))
    print(f"  {loc(i)}: formula = {next(g.objects(s, A.measurementFormula), '')!s:.140}")
print("signals:")
for s in sorted(set(g.subjects(A.isSignalOf, None)), key=loc):
    cues = set(g.objects(s, SKOS.hiddenLabel)) | set(g.objects(s, A.signalWord))
    print(f"  {loc(s)} role={[str(r) for r in g.objects(s, A.signalRole)]} cues={len(cues)}"
          f" definition={'yes' if (s, SKOS.definition, None) in g else 'NO'}"
          f" excludes={[loc(x) for x in g.objects(s, A.excludesSignal)]} of={sorted({loc(c) for c in g.objects(s, A.isSignalOf)})}")
gcis = [b for b in g.subjects(OWL.intersectionOf, None) if (b, RDFS.subClassOf, None) in g]
print("evidence rules (anonymous intersection ⊑ class):", len(gcis),
      dict(Counter(loc(o) for b in gcis for o in g.objects(b, RDFS.subClassOf))))
types = set(g.subjects(RDF.type, A.EvidenceInformationContent))
directed = {t for t in types if (t, A.isSentBy, None) in g}
print(f"document types: {len(types)} | with sending direction (isSentBy): {len(directed)}")
for c in sorted(g.subjects(A.concernsIndicator, None), key=loc):
    req = set(g.objects(c, A.requiresDocumentType))
    und = sorted(loc(t) for t in req if t not in directed)
    if und:
        print(f"  gap: context {loc(c)} requires types without direction: {und}")
