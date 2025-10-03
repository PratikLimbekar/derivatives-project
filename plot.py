import os
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Define the source folder containing CSV files
source_folder = 'data2'  # Replace with your folder path

# Create the output folder for plots
output_folder = 'plot'
os.makedirs(output_folder, exist_ok=True)

# Get all CSV files from the source folder
csv_files = [f for f in os.listdir(source_folder) if f.endswith('.csv')]

# Process each CSV file
for csv_file in csv_files:
    try:
        # Read the CSV file
        file_path = os.path.join(source_folder, csv_file)
        df = pd.read_csv(file_path, index_col=0, parse_dates=True)
        
        # Create the plot
        plt.figure(figsize=(12, 6))
        plt.plot(df.index, df['High'], linewidth=1.5, color='#2E86AB')
        
        # Customize the plot
        plt.title(csv_file, fontsize=14, fontweight='bold')
        plt.xlabel('Timestamp', fontsize=11)
        plt.ylabel('High', fontsize=11)
        plt.grid(True, alpha=0.3, linestyle='--')
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        # Save the plot
        plot_filename = f"{Path(csv_file).stem}.png"
        plot_path = os.path.join(output_folder, plot_filename)
        plt.show()
        plt.savefig(plot_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"✓ Processed and saved: {plot_filename}")
        
    except Exception as e:
        print(f"✗ Error processing {csv_file}: {str(e)}")

print(f"\nAll plots saved to '{output_folder}' folder")