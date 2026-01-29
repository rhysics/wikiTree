import ROOT as R
import xml.etree.ElementTree as ET

ns = "{http://www.mediawiki.org/xml/export-0.11/}"


def create_tree():
    tree = R.TTree("wiki_revisions", "Wikipedia Revisions Data")

    tree.Branch("n_rev", R.nullptr, "n_rev/I")
    tree.Branch("timestamp", R.nullptr, "timestamp/C")
    tree.Branch("comment", R.nullptr, "comment/C")
    tree.Branch("n_char", R.nullptr, "n_char/I")
    tree.Branch("n_words", R.nullptr, "n_words/I")
    tree.Branch("n_citations", R.nullptr, "n_citations/I")
    tree.Branch("n_new_citations", R.nullptr, "n_new_citations/I")
    tree.Branch("text", R.nullptr, "text/C")
    tree.Branch("sentiment_score", R.nullptr, "sentiment_score/F")
    tree.Branch("bias_score", R.nullptr, "bias_score/F")
    tree.Branch("toxicity_score", R.nullptr, "toxicity_score/F")


    return tree


def fill_tree(tree, data):
    for entry in data:
        tree.n_rev = entry["n_rev"]
        tree.timestamp = entry["timestamp"]
        tree.comment = entry["comment"]
        tree.n_char = entry["n_char"]
        tree.n_words = entry["n_words"]
        tree.n_citations = entry["n_citations"]
        tree.n_new_citations = entry["n_new_citations"]
        tree.text = entry["text"]
        tree.sentiment_score = entry["sentiment_score"]
        tree.bias_score = entry["bias_score"]
        tree.toxicity_score = entry["toxicity_score"]
        tree.Fill()

    return tree


def clean_text(text : str) -> str:
    """Cleans the text by removing newlines and extra spaces."""
    return ' '.join(text.split())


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
        citation = text[start + 5:end].strip()
        citations.append(citation)
        start = end + 6
    return citations


def parse_xml(file_path: str) -> list[dict]:
    revisions = []
    citations = []

    for event, elem in ET.iterparse(file_path, events=("end",)):
        if elem.tag == ns + "revision":
            timestamp = elem.findtext(ns + "timestamp", default="")
            comment = elem.findtext(ns + "comment", default="")
            text = elem.findtext(ns + "text", default="")
            revision_citations = extract_citations(text)

            # Store revision data
            revisions.append({
                "n_rev": len(revisions) + 1,
                "timestamp": timestamp,
                "comment": comment,
                "n_char": len(text),
                "n_words": len(text.split()),
                "rev_citations": revision_citations, # Placeholder for citations
                "n_citations": len(revision_citations), # Placeholder for number of citations
                "n_new_citations": 0,  # Placeholder for new citations
                "text": clean_text(text),
                "sentiment_score": None,  # Placeholder for sentiment score
                "bias_score": None,    # Placeholder for bias score
                "toxicity_score": None  # Placeholder for toxicity score
            })

            elem.clear()  # frees memory
    rfile = R.TFile("wiki_revisions.root", "RECREATE")
    tree = create_tree()
    fill_tree(tree, revisions)
    tree.Write()
    rfile.Close()
    return revisions
