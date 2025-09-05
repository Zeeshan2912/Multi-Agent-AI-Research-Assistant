import matplotlib.pyplot as plt
import os

def generate_ev_adoption_chart(years, adoption_rates, output_path="data/ev_adoption.png"):
    plt.figure(figsize=(6,4))
    plt.plot(years, adoption_rates, marker='o')
    plt.title('EV Adoption Trend')
    plt.xlabel('Year')
    plt.ylabel('Adoption (%)')
    plt.grid(True)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, bbox_inches='tight')
    plt.close()
    return output_path

def generate_competitor_chart(companies, market_share, output_path="data/competitors.png"):
    plt.figure(figsize=(6,4))
    plt.bar(companies, market_share)
    plt.title('EV Market Share by Company')
    plt.ylabel('Market Share (%)')
    plt.grid(axis='y')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, bbox_inches='tight')
    plt.close()
    return output_path
