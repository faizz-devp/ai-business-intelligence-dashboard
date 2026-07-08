import google.generativeai as genai
import os
from dotenv import load_dotenv

# ----------------------------------------
# Load Environment Variables
# ----------------------------------------
load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ----------------------------------------
# Gemini Model
# ----------------------------------------
model = genai.GenerativeModel("gemini-2.5-flash")


# ----------------------------------------
# Generate AI Business Insights
# ----------------------------------------
def generate_business_insights(summary):

    prompt = f"""
You are a Senior Business Intelligence Consultant preparing a report for company executives.

Your goal is to write a professional business report based ONLY on the provided business summary.

Business Summary
----------------
{summary}

========================
STRICT RULES
========================

1. Use professional business English.

2. NEVER invent any numbers or statistics.

3. ONLY use the numbers provided.

4. Leave one blank line between every paragraph.

5. Use proper Markdown formatting.

6. Use headings using # and ##.

7. Use bullet points where appropriate.

8. Bold important business metrics only.

Example:
**$2.30 Million**
**12.46%**
**5,009 Orders**

9. Never merge words together.

Incorrect:
2.30Million
intotalsales
equatingtoapproximately

Correct:
$2.30 Million
in total sales
equating to approximately

10. Format all currency professionally.

Examples:

$2,297,200.86

or

Approximately **$2.30 Million**

11. Keep every paragraph short.

12. Do NOT repeat the same information.

13. Do NOT use unnecessary marketing language.

14. Write like a real Business Intelligence Consultant.

========================
REPORT STRUCTURE
========================

# 📌 Executive Summary

Write a concise overview (3–5 sentences).

---

# 📊 Key Insights

Create the following subsections:

## Sales Performance

Discuss:
- Total Sales
- Average Order Value
- Sales distribution

## Profit Performance

Discuss:
- Total Profit
- Profit Margin
- Profitability

## Order Performance

Discuss:
- Total Orders
- Customer purchasing behaviour

## Business Health

Summarize overall business performance.

---

# ⚠️ Risks

Identify realistic risks based ONLY on the provided data.

Use bullet points.

---

# 💡 Business Recommendations

Provide 5 actionable recommendations.

Each recommendation should explain WHY it is useful.

---

# 🎯 Final Conclusion

Write one professional concluding paragraph.

Keep the report concise, executive-friendly, and easy to read.
"""

    response = model.generate_content(prompt)

    return response.text