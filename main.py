import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))



def qualify_lead(lead):
    prompt = f"""
    You are a senior sales expert. Qualify this lead using both BANT and CHAMP.
    
    Lead Details:
    {lead}

    Provide output in structured JSON:
    {{
      "bant_score": "",
      "champ_score": "",
      "qualification_summary": "",
      "recommended_action": ""
    }}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You qualify sales leads."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    sample_lead = {
        "name": "John Doe",
        "company": "XYZ Corp",
        "budget": "Medium",
        "need": "Looking to automate fleet operations",
        "authority": "Decision Maker",
        "timeline": "1–3 months",
        "pain_points": "Manual processes, slow reporting"
    }

    print(qualify_lead(sample_lead))
