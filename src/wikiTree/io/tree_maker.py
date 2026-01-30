from email.mime import text
import ROOT as R
import xml.etree.ElementTree as ET
from array import array

ns = "{http://www.mediawiki.org/xml/export-0.11/}"

# branch variables

n_char = array("d", [0])
n_rev = array("i", [0])
# timestamp = array('c', b' ' * 20)
# comment = array('c', b' ' * 255)
n_words = array("i", [0])
new_words = array("i", [0])
n_citations = array("i", [0])
n_new_citations = array("i", [0])
# text = array('c', b' ' * 10000)
sentiment_score = array("f", [0.0])
bias_score = array("f", [0.0])
toxicity_score = array("f", [0.0])


def create_tree():
    tree = R.TTree("wiki_revisions", "Wikipedia Revisions Data")
    tree.Branch("n_rev", n_rev, "n_rev/I")
    # tree.Branch("timestamp", R.nullptr, "timestamp/C")
    # tree.Branch("comment", R.nullptr, "comment/C")
    tree.Branch("n_char", n_char, "n_char/D")
    tree.Branch("n_words", n_words, "n_words/I")
    tree.Branch("new_words", new_words, "new_words/I")
    tree.Branch("n_citations", n_citations, "n_citations/I")
    tree.Branch("n_new_citations", n_new_citations, "n_new_citations/I")
    # tree.Branch("text", R.nullptr, "text/C")
    tree.Branch("sentiment_score", sentiment_score, "sentiment_score/F")
    tree.Branch("bias_score", bias_score, "bias_score/F")
    tree.Branch("toxicity_score", toxicity_score, "toxicity_score/F")
    return tree


def fill_tree(tree, data):
    for entry in data:
        n_rev[0] = entry["n_rev"]
        # timestamp[:] = entry["timestamp"].encode('utf-8')
        # comment[:] = entry["comment"].encode('utf-8')
        n_char[0] = entry["n_char"]
        n_words[0] = entry["n_words"]
        new_words[0] = entry["new_words"]
        n_citations[0] = entry["n_citations"]
        n_new_citations[0] = entry["n_new_citations"]
        # text[:] = entry["text"].encode('utf-8')
        sentiment_score[0] = (
            entry["sentiment_score"] if entry["sentiment_score"] is not None else -1.0
        )
        bias_score[0] = entry["bias_score"] if entry["bias_score"] is not None else -1.0
        toxicity_score[0] = (
            entry["toxicity_score"] if entry["toxicity_score"] is not None else -1.0
        )
        tree.Fill()

    return tree


def clean_text(text: str) -> str:
    """Cleans the text by removing newlines and extra spaces."""
    return " ".join(text.split())


def source_score(text: str) -> float:
    """Calculates a trust source score for the text."""
    # Placeholder implementation for source scoring
    return 0.0


def extract_citations(text: str) -> list:
    """Extracts citations from the text."""
    # Placeholder implementation for citation extraction
    citations = []
    start = 0
    while True:
        start = text.find("<ref>", start)
        if start == -1:
            break
        end = text.find("</ref>", start)
        if end == -1:
            break
        citation = text[start + 5 : end].strip()
        citations.append(citation)
        start = end + 6
    return citations


def diff_with_parent_text(parent: str, child: str) -> str:
    """Create diff of text, calculate associated scores"""

    return ""


def parse_xml(file_path: str) -> None:
    fname = file_path.split("/")[-1].replace(".xml", "")
    revisions = []
    citations = []
    parent_text = ""
    for event, elem in ET.iterparse(file_path, events=("end",)):
        if elem.tag == ns + "revision":
            timestamp = elem.findtext(ns + "timestamp", default="")
            comment = elem.findtext(ns + "comment", default="")
            text = elem.findtext(ns + "text", default="")
            cleaned_text = clean_text(text)
            revision_citations = extract_citations(text)
            new_words = (
                len((cleaned_text.split())) - len(clean_text(parent_text).split())
                if parent_text
                else len(cleaned_text.split())
            )
            # Store revision data
            revisions.append(
                {
                    "n_rev": len(revisions) + 1,
                    "timestamp": timestamp,
                    "comment": comment,
                    "n_char": len(text),
                    "n_words": len(cleaned_text.split()),
                    "new_words": new_words,
                    "rev_citations": revision_citations,  # Placeholder for citations
                    "n_citations": len(
                        revision_citations
                    ),  # Placeholder for number of citations
                    "n_new_citations": 0,  # Placeholder for new citations
                    "text": cleaned_text,
                    "sentiment_score": None,  # Placeholder for sentiment score
                    "bias_score": None,  # Placeholder for bias score
                    "toxicity_score": None,  # Placeholder for toxicity score
                }
            )

            parent_text = cleaned_text
            elem.clear()  # clear memory
    rfile = R.TFile(f"{fname}.root", "RECREATE")
    tree = create_tree()
    fill_tree(tree, revisions)
    tree.Write()
    rfile.Close()
    return None
