from backend.app.services.llm_service import analyze_complaint

def test_analyze_complaint():
    result=analyze_complaint("No electricity for 4 months")
    print(result)
    print("Analysing")

if __name__=="__main__":
    test_analyze_complaint()