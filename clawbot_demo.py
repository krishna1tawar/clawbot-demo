import pandas as pd

# ----------------------------------------
# ClawBot-style reasoning engine (offline)
# ----------------------------------------
def analyze(task, data):
    if task == "performance_summary":
        inefficient = data[(data["spend"] > 300) & (data["conversions"] < 5)]
        efficient = data[(data["cpa"] < 25) & (data["conversions"] >= 7)]

        output = "🔴 Campaigns needing attention:\n"
        for _, r in inefficient.iterrows():
            output += f"- {r['campaign']} | Spend ${r['spend']} | CPA ${r['cpa']}\n"

        output += "\n🟢 Strong performing campaigns:\n"
        for _, r in efficient.iterrows():
            output += f"- {r['campaign']} | Conversions {r['conversions']} | CPA ${r['cpa']}\n"

        output += "\n✅ Recommended actions:\n"
        output += "- Reduce spend on inefficient campaigns\n"
        output += "- Scale Brand and Remarketing campaigns\n"

        return output

    if task == "search_terms":
        wasted = data[(data["spend"] > 50) & (data["conversions"] == 0)]

        output = "Wasted search terms detected:\n"
        for _, r in wasted.iterrows():
            output += f"- {r['term']} | Spend ${r['spend']}\n"

        output += "\nSuggested negative keywords:\n- free\n- how to\n- myself\n"
        return output

    if task == "competitor_research":
        output = "Competitors in auction insights:\n"
        for _, r in data.iterrows():
            output += f"- {r['competitor']} | Overlap {r['impression_overlap']} | Trend {r['trend']}\n"

        output += "\nAction: Monitor competitors with increasing overlap\n"
        return output

    if task == "ad_copy":
        top_ads = data.sort_values("conversions", ascending=False).head(3)

        output = "Top-performing ad themes detected:\n"
        for _, r in top_ads.iterrows():
            output += f"- {r['headline']} | Conversions {r['conversions']}\n"

        output += "\nNew ad headline ideas:\n"
        output += "1. Scale Faster With Proven Google Ads\n"
        output += "2. Lower CPA Without Wasting Spend\n"
        output += "3. Performance-Driven PPC Experts\n"
        return output

    if task == "weekly_report":
        output = "Weekly account summary:\n"
        output += f"- Total Spend: ${data['spend'].sum()}\n"
        output += f"- Total Conversions: {data['conversions'].sum()}\n"
        output += f"- Avg CPA: ${round(data['cpa'].mean(), 2)}\n"
        output += "\nRecommendation: Continue scaling efficient campaigns\n"
        return output

    if task == "landing_page_audit":
        slow = data[data["load_time"] > 4]

        output = "Landing page issues detected:\n"
        for _, r in slow.iterrows():
            output += f"- {r['url']} | Load time {r['load_time']}s | CTA {r['has_cta']}\n"

        output += "\nSuggested fixes:\n- Improve page speed\n- Add clear CTA above the fold\n"
        return output

    if task == "campaign_structure":
        issues = data[data["utm_campaign"].isna() | (data["utm_campaign"] == "")]

        output = "Campaign structure issues:\n"
        for _, r in issues.iterrows():
            output += f"- {r['campaign_name']} | Missing UTM\n"

        output += "\nFixes:\n- Standardize naming\n- Ensure UTMs on all campaigns\n"
        return output

    if task == "script_debugging":
        output = "Script issues found:\n"
        if "var" in data and ";" not in data:
            output += "- Possible missing semicolons\n"
        output += "- Check variable declarations and loop limits\n"
        output += "\nSuggested fixes provided\n"
        return output


# ----------------------------------------
# Workflow runner
# ----------------------------------------
def run_workflow(choice):
    if choice == "1":
        df = pd.read_csv("data/performance_yesterday.csv")
        print("\n=== Morning Performance Summary ===")
        print(analyze("performance_summary", df))

    elif choice == "2":
        df = pd.read_csv("data/search_terms.csv")
        print("\n=== Search Term Analysis ===")
        print(analyze("search_terms", df))

    elif choice == "3":
        df = pd.read_csv("data/auction_insights.csv")
        print("\n=== Competitor Research ===")
        print(analyze("competitor_research", df))

    elif choice == "4":
        df = pd.read_csv("data/ads.csv")
        print("\n=== Ad Copy Variations ===")
        print(analyze("ad_copy", df))

    elif choice == "5":
        df = pd.read_csv("data/weekly_metrics.csv")
        print("\n=== Weekly Client Report ===")
        print(analyze("weekly_report", df))

    elif choice == "6":
        df = pd.read_csv("data/landing_pages.csv")
        print("\n=== Landing Page Audit ===")
        print(analyze("landing_page_audit", df))

    elif choice == "7":
        df = pd.read_csv("data/campaign_structure.csv")
        print("\n=== Campaign Structure Review ===")
        print(analyze("campaign_structure", df))

    elif choice == "8":
        with open("data/ads_script.js") as f:
            script = f.read()
        print("\n=== Script Debugging ===")
        print(analyze("script_debugging", script))

    else:
        print("\n❌ Invalid choice. Please select 1–8.")


# ----------------------------------------
# Main loop
# ----------------------------------------
def main():
    print("Hello Sir 👋\n")

    while True:
        print("Which feature would you like to use?")
        print("1. Morning performance summary")
        print("2. Search term analysis")
        print("3. Competitor research")
        print("4. Ad copy variations")
        print("5. Weekly client reports")
        print("6. Landing page audits")
        print("7. Campaign structure reviews")
        print("8. Script debugging")
        print("\nType 'q' or 'quit' to exit.\n")

        choice = input("Enter your choice (1-8): ").strip().lower()

        if choice in ["q", "quit"]:
            print("\nGoodbye Sir 👋 Have a great day.")
            break

        run_workflow(choice)
        print("\n----------------------------------------\n")


if __name__ == "__main__":
    main()