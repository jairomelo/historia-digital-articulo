# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "requests>=2.34.2"
# ]
# ///


import requests
import argparse
import json

ENDPOINT = "http://localhost:23119/zotseek/search?"

def format_response(response, semantic_score_thresshold):
    results = [
        result for result in response.get("results", [])
        if result.get("semanticScore", 0.0) >= semantic_score_thresshold
    ]

    header_text = "========================\n"
    header_text += f"{len(results)} results\n"
    header_text += "========================\n"
    
    print(header_text)
    
    for result in results:
        score = result.get("semanticScore", 0.0)
        authors = result.get("authors", "")
        year = result.get("year", "")
        title = result.get("title", "")
        matched_chunk = result.get("matchedChunk", {})
        page = matched_chunk.get("page", "")    
        snippet = matched_chunk.get("snippet", "")
        
        links = result.get("links")
        if links is None:
            links = {}
        zotero = links.get("select", "")
        pdf = links.get("openPdf", "")
        
        result_box = "----------------------------\n\n"
        result_box += f"Score {round(float(score) * 100, 2)} % >> "
        result_box += f"{authors} ({year}), \"{title}\"\n"
        result_box += "----------------------------\n\n"
        result_box += f"(p. {page}) >> "
        result_box += f"{snippet}\n\n"
        result_box += "----------------------------\n\n"
        result_box += "LINKS:\n"
        result_box += f"Zotero: {zotero}\n"
        result_box += f"PDF: {pdf}\n"
        
        result_box += "----------------------------\n\n"
        
        print(result_box)
            

def zotseek_query(query="", endpoint=ENDPOINT, 
                  limit=5, 
                  mode="semantic",
                  semantic_score_thresshold=0.8, 
                  return_raw = False):
    
    headers = {}
    search_params = {
        "q": query,
        "mode": mode,
        "topK": limit
    }
    response = requests.get(
        endpoint,
        params=search_params,
        headers=headers,
        timeout=30,
        allow_redirects=False
    )
    
    response.raise_for_status()
    if return_raw:
        return response.json()
    
    format_response(response.json(), semantic_score_thresshold)


def main():
    parser = argparse.ArgumentParser(description="Query ZotSeek API")
    parser.add_argument("query", help="Query string to search")
    parser.add_argument("-e", "--endpoint", type=str, default=ENDPOINT, help="ZotSeek API endpoint")
    parser.add_argument("-l", "--limit", type=int, default=5, help="Maximum number of results to request before filtering")
    parser.add_argument("-m", "--mode", type=str, default="semantic", help="Search mode")
    parser.add_argument("-s", "--semantic_score_thresshold", type=float, default=0.8, help="Minimum semantic score threshold for results")
    parser.add_argument("-r", "--return_raw", action="store_true", help="Return raw response")
    
    args = parser.parse_args()
    
    result = zotseek_query(
        query=args.query,
        endpoint=args.endpoint,
        limit=args.limit,
        semantic_score_thresshold=args.semantic_score_thresshold,
        return_raw=args.return_raw
    )
    if args.return_raw:
        print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
