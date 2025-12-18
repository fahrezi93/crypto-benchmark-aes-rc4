import os
import time
import tracemalloc
from Crypto.Cipher import AES, ARC4
from Crypto.Util.Padding import pad
from Crypto.Random import get_random_bytes
import pandas as pd
import matplotlib.pyplot as plt


class CryptoBenchmark:
    """Class to handle cryptographic algorithm benchmarking"""
    
    def __init__(self):
        self.results = []
        self.file_sizes = {
            '100KB': 100 * 1024,
            '1MB': 1 * 1024 * 1024,
            '5MB': 5 * 1024 * 1024,
            '10MB': 10 * 1024 * 1024
        }
        self.data_dir = 'benchmark_data'
        
    def generate_test_files(self):
        """Generate dummy text files for testing"""
        print("=" * 60)
        print("STEP 1: Generating Test Files")
        print("=" * 60)
        
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            
        for size_name, size_bytes in self.file_sizes.items():
            filepath = os.path.join(self.data_dir, f'test_{size_name}.txt')
            
            if not os.path.exists(filepath):
                print(f"Creating {size_name} test file...")
                with open(filepath, 'w') as f:
                    # Generate random text data
                    chunk_size = 1024  # Write in 1KB chunks
                    chunks_needed = size_bytes // chunk_size
                    
                    for i in range(chunks_needed):
                        # Create varied content to simulate real data
                        content = f"This is test data line {i}. " * 50
                        f.write(content[:chunk_size])
                        
                print(f"✓ Created: {filepath} ({size_name})")
            else:
                print(f"✓ File already exists: {filepath}")
                
        print()
    
    def encrypt_aes(self, data, key):
        """Encrypt data using AES-128 in ECB mode"""
        cipher = AES.new(key, AES.MODE_ECB)
        padded_data = pad(data, AES.block_size)
        encrypted = cipher.encrypt(padded_data)
        return encrypted
    
    def encrypt_rc4(self, data, key):
        """Encrypt data using RC4 (ARC4)"""
        cipher = ARC4.new(key)
        encrypted = cipher.encrypt(data)
        return encrypted
    
    def measure_performance(self, algorithm_name, encrypt_func, data, key):
        """Measure encryption time and memory usage"""
        # Start memory tracking
        tracemalloc.start()
        
        # Measure encryption time
        start_time = time.time()
        encrypted_data = encrypt_func(data, key)
        end_time = time.time()
        
        # Get peak memory usage
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        encryption_time = end_time - start_time
        peak_memory_mb = peak / (1024 * 1024)  # Convert to MB
        
        return encryption_time, peak_memory_mb
    
    def run_benchmark(self):
        """Run the complete benchmark suite"""
        print("=" * 60)
        print("STEP 2: Running Encryption Benchmarks")
        print("=" * 60)
        
        # Generate keys (AES-128 requires 16 bytes, RC4 can use any length)
        aes_key = get_random_bytes(16)  # 128-bit key
        rc4_key = get_random_bytes(16)  # Using same length for fairness
        
        for size_name, size_bytes in self.file_sizes.items():
            filepath = os.path.join(self.data_dir, f'test_{size_name}.txt')
            
            print(f"\nBenchmarking with {size_name} file...")
            
            # Read file data
            with open(filepath, 'rb') as f:
                data = f.read()
            
            # Benchmark AES
            print(f"  → Testing AES-128 (ECB mode)...")
            aes_time, aes_memory = self.measure_performance(
                'AES-128',
                self.encrypt_aes,
                data,
                aes_key
            )
            
            self.results.append({
                'Algorithm': 'AES-128',
                'File Size': size_name,
                'Time (seconds)': round(aes_time, 6),
                'Memory (MB)': round(aes_memory, 4)
            })
            
            print(f"     Time: {aes_time:.6f}s | Memory: {aes_memory:.4f} MB")
            
            # Benchmark RC4
            print(f"  → Testing RC4...")
            rc4_time, rc4_memory = self.measure_performance(
                'RC4',
                self.encrypt_rc4,
                data,
                rc4_key
            )
            
            self.results.append({
                'Algorithm': 'RC4',
                'File Size': size_name,
                'Time (seconds)': round(rc4_time, 6),
                'Memory (MB)': round(rc4_memory, 4)
            })
            
            print(f"     Time: {rc4_time:.6f}s | Memory: {rc4_memory:.4f} MB")
        
        print()
    
    def save_results(self):
        """Save results to CSV and display as DataFrame"""
        print("=" * 60)
        print("STEP 3: Saving Results")
        print("=" * 60)
        
        # Create DataFrame
        df = pd.DataFrame(self.results)
        
        # Display results
        print("\n📊 BENCHMARK RESULTS:")
        print(df.to_string(index=False))
        print()
        
        # Save to CSV
        csv_filename = 'crypto_benchmark_results.csv'
        df.to_csv(csv_filename, index=False)
        print(f"✓ Results saved to: {csv_filename}")
        print()
        
        return df
    
    def generate_charts(self, df):
        """Generate comparison bar charts"""
        print("=" * 60)
        print("STEP 4: Generating Visualization")
        print("=" * 60)
        
        # Prepare data for plotting
        file_sizes_order = ['100KB', '1MB', '5MB', '10MB']
        aes_data = df[df['Algorithm'] == 'AES-128'].set_index('File Size')
        rc4_data = df[df['Algorithm'] == 'RC4'].set_index('File Size')
        
        # Create figure with two subplots
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        fig.suptitle('AES-128 vs RC4: Performance Comparison', fontsize=16, fontweight='bold')
        
        # Plot 1: Encryption Time Comparison
        x_pos = range(len(file_sizes_order))
        width = 0.35
        
        aes_times = [aes_data.loc[size, 'Time (seconds)'] for size in file_sizes_order]
        rc4_times = [rc4_data.loc[size, 'Time (seconds)'] for size in file_sizes_order]
        
        bars1 = ax1.bar([x - width/2 for x in x_pos], aes_times, width, 
                        label='AES-128', color='#2E86AB', alpha=0.8)
        bars2 = ax1.bar([x + width/2 for x in x_pos], rc4_times, width,
                        label='RC4', color='#A23B72', alpha=0.8)
        
        ax1.set_xlabel('File Size', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Encryption Time (seconds)', fontsize=12, fontweight='bold')
        ax1.set_title('Encryption Speed Comparison', fontsize=13)
        ax1.set_xticks(x_pos)
        ax1.set_xticklabels(file_sizes_order)
        ax1.legend()
        ax1.grid(axis='y', alpha=0.3)
        
        # Add value labels on bars
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax1.text(bar.get_x() + bar.get_width()/2., height,
                        f'{height:.4f}s',
                        ha='center', va='bottom', fontsize=9)
        
        # Plot 2: Memory Usage Comparison
        aes_memory = [aes_data.loc[size, 'Memory (MB)'] for size in file_sizes_order]
        rc4_memory = [rc4_data.loc[size, 'Memory (MB)'] for size in file_sizes_order]
        
        bars3 = ax2.bar([x - width/2 for x in x_pos], aes_memory, width,
                        label='AES-128', color='#2E86AB', alpha=0.8)
        bars4 = ax2.bar([x + width/2 for x in x_pos], rc4_memory, width,
                        label='RC4', color='#A23B72', alpha=0.8)
        
        ax2.set_xlabel('File Size', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Peak Memory Usage (MB)', fontsize=12, fontweight='bold')
        ax2.set_title('Memory Usage Comparison', fontsize=13)
        ax2.set_xticks(x_pos)
        ax2.set_xticklabels(file_sizes_order)
        ax2.legend()
        ax2.grid(axis='y', alpha=0.3)
        
        # Add value labels on bars
        for bars in [bars3, bars4]:
            for bar in bars:
                height = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width()/2., height,
                        f'{height:.2f}MB',
                        ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        
        # Save figure
        chart_filename = 'crypto_benchmark_chart.png'
        plt.savefig(chart_filename, dpi=300, bbox_inches='tight')
        print(f"✓ Chart saved to: {chart_filename}")
        
        # Display the plot
        plt.show()
        print()
    
    def run_complete_analysis(self):
        """Execute the complete benchmark analysis"""
        print("\n" + "=" * 60)
        print("CRYPTOGRAPHIC ALGORITHM BENCHMARK: AES vs RC4")
        print("=" * 60)
        print()
        
        try:
            # Step 1: Generate test files
            self.generate_test_files()
            
            # Step 2: Run benchmarks
            self.run_benchmark()
            
            # Step 3: Save results
            df = self.save_results()
            
            # Step 4: Generate charts
            self.generate_charts(df)
            
            print("=" * 60)
            print("✓ BENCHMARK COMPLETE!")
            print("=" * 60)
            print("\n📁 Generated Files:")
            print("   • crypto_benchmark_results.csv")
            print("   • crypto_benchmark_chart.png")
            print(f"   • Test data files in '{self.data_dir}/' directory")
            print()
            
        except Exception as e:
            print(f"\n❌ Error during benchmark: {str(e)}")
            raise


def main():
    """Main execution function"""
    benchmark = CryptoBenchmark()
    benchmark.run_complete_analysis()


if __name__ == "__main__":
    main()
