
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import seaborn as sns

def generate_static_dashboard():
    # Load data
    try:
        df = pd.read_csv('data/sales_data.csv')
    except FileNotFoundError:
        print("Error: data/sales_data.csv not found.")
        return

    # Define Tiers
    def get_tier(sales):
        if sales > 66000:
            return 'High'
        elif sales > 33000:
            return 'Medium'
        else:
            return 'Low'

    df['Tier'] = df['sales_amount'].apply(get_tier)
    
    # Map colors to tiers
    color_map = {'High': '#00C853', 'Medium': '#FFAB00', 'Low': '#D50000'} # Green, Amber, Red
    
    # Set up the plot (Dark theme)
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(15, 10))
    
    # Plot the data points
    # We simply plot lat/lon. 
    # Note: Longitude is X, Latitude is Y
    
    for tier, color in color_map.items():
        subset = df[df['Tier'] == tier]
        ax.scatter(subset['longitude'], subset['latitude'], 
                   c=color, label=tier, alpha=0.7, edgecolors='white', s=subset['sales_amount']/500)

    # Decorate the plot to look like a map dashboard
    ax.set_title("Sales Territory Performance Map (Preview)", fontsize=20, pad=20)
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.legend(title="Performance Tier")
    
    # Add a grid to resemble map lines
    ax.grid(True, linestyle='--', alpha=0.2)
    
    # Add some text stats
    total_sales = df['sales_amount'].sum()
    avg_growth = df['growth_percentage'].mean()
    top_region = df.groupby('region_name')['sales_amount'].sum().idxmax()
    
    stats_text = (
        f"Total Sales: ${total_sales:,.2f}\n"
        f"Avg Growth: {avg_growth:.2f}%\n"
        f"Top Region: {top_region}"
    )
    
    # Place text box in top left
    props = dict(boxstyle='round', facecolor='gray', alpha=0.3)
    ax.text(0.02, 0.98, stats_text, transform=ax.transAxes, fontsize=12,
            verticalalignment='top', bbox=props)

    # Save the output
    output_path = 'sales_territory_map_preview.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Map visualization generated: {output_path}")
    
    # Print summary to console for the user to see immediately
    print("\n--- Dashboard Data Summary ---")
    print(f"Total Sales: ${total_sales:,.2f}")
    print(f"Average Growth: {avg_growth:.2f}%")
    print(f"Best Performing Region: {top_region}")
    print("\nSales by Region:")
    print(df.groupby('region_name')['sales_amount'].sum().sort_values(ascending=False))

if __name__ == "__main__":
    generate_static_dashboard()
