#!/usr/bin/env python3
"""
Benchmarking tool for ASP Warehouse Planner.
Author: Vijaikumar Meenakshi Nandakumar
"""

import argparse
import subprocess
import time
import re
from pathlib import Path
import json


class WarehouseBenchmark:
    """Benchmark the warehouse planner on multiple instances."""
    
    def __init__(self, planner_path, instances_dir, timeout=300):
        self.planner_path = Path(planner_path)
        self.instances_dir = Path(instances_dir)
        self.timeout = timeout
        self.results = []
    
    def run_instance(self, instance_path, horizon=20):
        """Run the planner on a single instance."""
        instance_name = instance_path.stem
        print(f"\nBenchmarking {instance_name}...")
        
        cmd = [
            'clingo',
            str(self.planner_path),
            str(instance_path),
            f'-c horizon={horizon}',
            '--opt-mode=optN',
            '--quiet=1'
        ]
        
        start_time = time.time()
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            elapsed_time = time.time() - start_time
            
            # Parse results
            output = result.stdout
            
            # Check if satisfiable
            if 'UNSATISFIABLE' in output:
                return {
                    'instance': instance_name,
                    'status': 'UNSAT',
                    'time': elapsed_time,
                    'makespan': None,
                    'actions': None
                }
            
            # Extract makespan
            makespan_match = re.search(r'Optimization: (\d+)', output)
            makespan = int(makespan_match.group(1)) if makespan_match else None
            
            # Count actions
            action_count = len(re.findall(r'occurs\(', output))
            
            return {
                'instance': instance_name,
                'status': 'SAT',
                'time': elapsed_time,
                'makespan': makespan,
                'actions': action_count,
                'output': output
            }
            
        except subprocess.TimeoutExpired:
            return {
                'instance': instance_name,
                'status': 'TIMEOUT',
                'time': self.timeout,
                'makespan': None,
                'actions': None
            }
        except Exception as e:
            return {
                'instance': instance_name,
                'status': 'ERROR',
                'time': None,
                'makespan': None,
                'actions': None,
                'error': str(e)
            }
    
    def run_all(self, horizon=20):
        """Run benchmarks on all instances."""
        instance_files = sorted(self.instances_dir.glob('*.lp'))
        
        if not instance_files:
            print(f"No instance files found in {self.instances_dir}")
            return
        
        print(f"Found {len(instance_files)} instances")
        print(f"Planner: {self.planner_path}")
        print(f"Timeout: {self.timeout}s")
        print(f"Horizon: {horizon}")
        print("=" * 70)
        
        for instance_path in instance_files:
            result = self.run_instance(instance_path, horizon)
            self.results.append(result)
            
            # Print summary
            if result['status'] == 'SAT':
                print(f"  ✓ {result['instance']}: {result['time']:.2f}s, "
                      f"makespan={result['makespan']}, actions={result['actions']}")
            elif result['status'] == 'UNSAT':
                print(f"  ✗ {result['instance']}: UNSATISFIABLE")
            elif result['status'] == 'TIMEOUT':
                print(f"  ⏱ {result['instance']}: TIMEOUT")
            else:
                print(f"  ✗ {result['instance']}: ERROR - {result.get('error', 'Unknown')}")
        
        return self.results
    
    def print_summary(self):
        """Print benchmark summary."""
        print("\n" + "=" * 70)
        print("BENCHMARK SUMMARY")
        print("=" * 70)
        
        total = len(self.results)
        sat = sum(1 for r in self.results if r['status'] == 'SAT')
        unsat = sum(1 for r in self.results if r['status'] == 'UNSAT')
        timeout = sum(1 for r in self.results if r['status'] == 'TIMEOUT')
        error = sum(1 for r in self.results if r['status'] == 'ERROR')
        
        print(f"Total instances: {total}")
        print(f"  Solved: {sat} ({sat/total*100:.1f}%)")
        print(f"  Unsatisfiable: {unsat}")
        print(f"  Timeout: {timeout}")
        print(f"  Error: {error}")
        
        if sat > 0:
            avg_time = sum(r['time'] for r in self.results if r['status'] == 'SAT') / sat
            avg_makespan = sum(r['makespan'] for r in self.results if r['status'] == 'SAT') / sat
            print(f"\nAverage solving time: {avg_time:.2f}s")
            print(f"Average makespan: {avg_makespan:.1f}")
        
        print("\nDetailed Results:")
        print(f"{'Instance':<20} {'Status':<10} {'Time (s)':<12} {'Makespan':<10} {'Actions':<10}")
        print("-" * 70)
        for r in self.results:
            time_str = f"{r['time']:.2f}" if r['time'] else "N/A"
            makespan_str = str(r['makespan']) if r['makespan'] else "N/A"
            actions_str = str(r['actions']) if r['actions'] else "N/A"
            print(f"{r['instance']:<20} {r['status']:<10} {time_str:<12} "
                  f"{makespan_str:<10} {actions_str:<10}")
    
    def save_results(self, output_path):
        """Save results to JSON file."""
        with open(output_path, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"\nResults saved to {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description='Benchmark ASP Warehouse Planner')
    parser.add_argument('--planner', '-p', 
                       default='src/warehouse_planner.lp',
                       help='Path to planner file')
    parser.add_argument('--instances', '-i',
                       default='instances',
                       help='Path to instances directory')
    parser.add_argument('--horizon', type=int, default=20,
                       help='Time horizon (default: 20)')
    parser.add_argument('--timeout', type=int, default=300,
                       help='Timeout in seconds (default: 300)')
    parser.add_argument('--output', '-o',
                       help='Output JSON file for results')
    
    args = parser.parse_args()
    
    benchmark = WarehouseBenchmark(
        args.planner,
        args.instances,
        timeout=args.timeout
    )
    
    benchmark.run_all(horizon=args.horizon)
    benchmark.print_summary()
    
    if args.output:
        benchmark.save_results(args.output)


if __name__ == '__main__':
    main()
