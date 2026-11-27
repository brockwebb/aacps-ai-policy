"""graphs/aacps-policy-dm/emit.py, kind `work`: the authorship half (Person, AuthoredBy, Organization, AffiliatedWith)
is built only when the graph's spec declares those classes (AP-03; squiddy SQ-146 `emitter-cannot-write`; the K-001
guard the seed uses for `Decision`). This graph declares none of them (fss-policy-kg's Document carries no
authorship), so a work entry that names an author emits its Work with `authors_raw` and no KeyError; a graph that
declares them gets the nodes."""

from __future__ import annotations

import importlib
import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace

REPO = Path(__file__).resolve().parent.parent
GRAPH = REPO / "graphs/aacps-policy-dm"
spec = importlib.util.spec_from_file_location("aacps_emit_authorship", GRAPH / "emit.py")
emit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(emit)
sys.path.insert(0, str(GRAPH / "schema/generated"))
schema = importlib.import_module("aacps_policy_dm_pydantic")

GRAPH_STUB = SimpleNamespace(engine={"write": {"primary_class_by_kind": {"work": "Work"}}}, domain={})
ENTRY = {"id": "msde-k12-ai-guidance", "kind": "work", "title": "Guidance", "authors": ["A. Author"]}
RESOLVED = {"resolved": {"openalex": {"authorships": [
    {"position": 0, "display_name": "A. Author", "orcid": None, "openalex_author_id": None,
     "institutions": [{"display_name": "Maryland State Department of Education"}]}]}}}


class _Record:
    """Stands in for a generated class the spec would declare: keeps its keyword arguments."""

    def __init__(self, **kw):
        self.__dict__.update(kw)


def _declared(*names):
    return {n: type(n, (_Record,), {}) for n in names}


def test_an_authored_work_emits_only_its_work_when_the_spec_declares_no_authorship():
    classes = {"Work": schema.Work, "Supersedes": schema.Supersedes}
    out = emit.emit(ENTRY, RESOLVED, GRAPH_STUB, classes)
    assert [type(o) for o in out] == [schema.Work]
    assert out[0].authors_raw == ["A. Author"]


def test_declared_authorship_classes_are_built():
    classes = {"Work": schema.Work, "Supersedes": schema.Supersedes,
               **_declared("Person", "AuthoredBy", "Organization", "AffiliatedWith")}
    out = emit.emit(ENTRY, RESOLVED, GRAPH_STUB, classes)
    assert [type(o).__name__ for o in out] == ["Work", "Person", "AuthoredBy", "Organization", "AffiliatedWith"]


def test_person_without_organization_skips_only_the_affiliations():
    classes = {"Work": schema.Work, "Supersedes": schema.Supersedes, **_declared("Person", "AuthoredBy")}
    out = emit.emit(ENTRY, RESOLVED, GRAPH_STUB, classes)
    assert [type(o).__name__ for o in out] == ["Work", "Person", "AuthoredBy"]
