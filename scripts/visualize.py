#!/usr/bin/env python3
"""
Visualization tool for ASP Warehouse Planner solutions.
Author: Vijaikumar Meenakshi Nandakumar
"""

import argparse
import re
from collections import defaultdict
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
import numpy as np


class WarehouseVisualizer:
    """Visualizes warehouse robot movements and order fulfillment."""
    
    def __init__(self, instance_file, solution_file):
        self.instance_file = instance_file
        self.solution_file = solution_file
        self.grid_cells = set()
        self.highways = set()
        self.picking_stations = {}
        self.robots_init = {}
        self.shelves_init = {}
        self.actions = defaultdict(list)
        self.max_time = 0
        
    def parse_instance(self):
        """Parse the instance file to extract initial configuration."""
        with open(self.instance_file, 'r') as f:
            for line in f:
                line = line.strip()
                if line.startswith('%') or not line:
                    continue
                    
                # Parse nodes
                node_match = re.search(r'init\(object\(node,\d+\),value\(at,pair\((\d+),(\d+)\)\)\)', line)
                if node_match:
                    x, y = int(node_match.group(1)), int(node_match.group(2))
                    self.grid_cells.add((x, y))
                
                # Parse highways
                highway_match = re.search(r'init\(object\(highway,\d+\),value\(at,pair\((\d+),(\d+)\)\)\)', line)
                if highway_match:
                    x, y = int(highway_match.group(1)), int(highway_match.group(2))
                    self.highways.add((x, y))
                
                # Parse picking stations
                station_match = re.search(r'init\(object\(pickingStation,(\d+)\),value\(at,pair\((\d+),(\d+)\)\)\)', line)
                if station_match:
                    station_id = int(station_match.group(1))
                    x, y = int(station_match.group(2)), int(station_match.group(3))
                    self.picking_stations[station_id] = (x, y)
                
                # Parse robots
                robot_match = re.search(r'init\(object\(robot,(\d+)\),value\(at,pair\((\d+),(\d+)\)\)\)', line)
                if robot_match:
                    robot_id = int(robot_match.group(1))
                    x, y = int(robot_match.group(2)), int(robot_match.group(3))
                    self.robots_init[robot_id] = (x, y)
                
                # Parse shelves
                shelf_match = re.search(r'init\(object\(shelf,(\d+)\),value\(at,pair\((\d+),(\d+)\)\)\)', line)
                if shelf_match:
                    shelf_id = int(shelf_match.group(1))
                    x, y = int(shelf_match.group(2)), int(shelf_match.group(3))
                    self.shelves_init[shelf_id] = (x, y)
    
    def parse_solution(self):
        """Parse the solution file to extract robot actions."""
        with open(self.solution_file, 'r') as f:
            content = f.read()
            
        # Parse occurs predicates
        pattern = r'occurs\(object\(robot,(\d+)\),(\w+)(?:\((.*?)\))?,(\d+)\)'
        matches = re.findall(pattern, content)
        
        for match in matches:
            robot_id = int(match[0])
            action_type = match[1]
            action_params = match[2]
            time_step = int(match[3])
            
            self.max_time = max(self.max_time, time_step)
            
            action = {'type': action_type, 'params': action_params}
            self.actions[time_step].append((robot_id, action))
    
    def compute_positions(self):
        """Compute robot and shelf positions for each time step."""
        positions = {0: {
            'robots': self.robots_init.copy(),
            'shelves': self.shelves_init.copy(),
            'carries': {r: None for r in self.robots_init}
        }}
        
        for t in range(1, self.max_time + 1):
            prev = positions[t-1]
            current = {
                'robots': prev['robots'].copy(),
                'shelves': prev['shelves'].copy(),
                'carries': prev['carries'].copy()
            }
            
            if t in self.actions:
                for robot_id, action in self.actions[t]:
                    if action['type'] == 'move':
                        params = action['params'].split(',')
                        dx, dy = int(params[0]), int(params[1])
                        x, y = current['robots'][robot_id]
                        current['robots'][robot_id] = (x + dx, y + dy)
                        
                        # Move shelf if carrying
                        if current['carries'][robot_id]:
                            shelf_id = current['carries'][robot_id]
                            current['shelves'][shelf_id] = (x + dx, y + dy)
                    
                    elif action['type'] == 'pickup':
                        robot_pos = current['robots'][robot_id]
                        for shelf_id, shelf_pos in current['shelves'].items():
                            if shelf_pos == robot_pos:
                                current['carries'][robot_id] = shelf_id
                                break
                    
                    elif action['type'] == 'putdown':
                        current['carries'][robot_id] = None
            
            positions[t] = current
        
        return positions
    
    def visualize(self, save_path=None):
        """Create animated visualization of the warehouse operations."""
        positions = self.compute_positions()
        
        # Determine grid bounds
        if self.grid_cells:
            xs, ys = zip(*self.grid_cells)
            min_x, max_x = min(xs), max(xs)
            min_y, max_y = min(ys), max(ys)
        else:
            min_x, max_x = 0, 10
            min_y, max_y = 0, 10
        
        fig, ax = plt.subplots(figsize=(12, 10))
        
        def draw_frame(t):
            ax.clear()
            ax.set_xlim(min_x - 0.5, max_x + 0.5)
            ax.set_ylim(min_y - 0.5, max_y + 0.5)
            ax.set_aspect('equal')
            ax.grid(True, alpha=0.3)
            ax.set_title(f'Warehouse Operations - Time Step {t}/{self.max_time}', 
                        fontsize=16, fontweight='bold')
            
            # Draw grid cells
            for x, y in self.grid_cells:
                rect = Rectangle((x-0.5, y-0.5), 1, 1, 
                                linewidth=1, edgecolor='gray', 
                                facecolor='white', alpha=0.3)
                ax.add_patch(rect)
            
            # Draw highways
            for x, y in self.highways:
                rect = Rectangle((x-0.5, y-0.5), 1, 1, 
                                linewidth=2, edgecolor='orange', 
                                facecolor='yellow', alpha=0.4)
                ax.add_patch(rect)
            
            # Draw picking stations
            for station_id, (x, y) in self.picking_stations.items():
                rect = FancyBboxPatch((x-0.4, y-0.4), 0.8, 0.8,
                                     boxstyle="round,pad=0.05",
                                     linewidth=2, edgecolor='green',
                                     facecolor='lightgreen', alpha=0.6)
                ax.add_patch(rect)
                ax.text(x, y, f'PS{station_id}', ha='center', va='center',
                       fontsize=10, fontweight='bold')
            
            # Draw shelves not being carried
            state = positions[t]
            for shelf_id, (x, y) in state['shelves'].items():
                if shelf_id not in state['carries'].values():
                    rect = Rectangle((x-0.3, y-0.3), 0.6, 0.6,
                                    linewidth=2, edgecolor='brown',
                                    facecolor='burlywood', alpha=0.7)
                    ax.add_patch(rect)
                    ax.text(x, y, f'S{shelf_id}', ha='center', va='center',
                           fontsize=9, fontweight='bold')
            
            # Draw robots
            colors = ['red', 'blue', 'purple', 'orange', 'pink']
            for robot_id, (x, y) in state['robots'].items():
                color = colors[robot_id % len(colors)]
                circle = Circle((x, y), 0.35, linewidth=2,
                               edgecolor='black', facecolor=color, alpha=0.8)
                ax.add_patch(circle)
                ax.text(x, y, f'R{robot_id}', ha='center', va='center',
                       fontsize=10, fontweight='bold', color='white')
                
                # Draw carried shelf
                if state['carries'][robot_id]:
                    shelf_id = state['carries'][robot_id]
                    rect = Rectangle((x-0.2, y+0.4), 0.4, 0.3,
                                    linewidth=2, edgecolor='brown',
                                    facecolor='burlywood', alpha=0.9)
                    ax.add_patch(rect)
                    ax.text(x, y+0.55, f'S{shelf_id}', ha='center', va='center',
                           fontsize=7, fontweight='bold')
            
            # Draw legend
            legend_elements = [
                plt.Line2D([0], [0], marker='o', color='w', 
                          markerfacecolor='red', markersize=10, label='Robot'),
                plt.Line2D([0], [0], marker='s', color='w',
                          markerfacecolor='burlywood', markersize=10, label='Shelf'),
                plt.Line2D([0], [0], marker='s', color='w',
                          markerfacecolor='lightgreen', markersize=10, label='Picking Station'),
                plt.Line2D([0], [0], marker='s', color='w',
                          markerfacecolor='yellow', markersize=10, label='Highway')
            ]
            ax.legend(handles=legend_elements, loc='upper right', fontsize=10)
        
        # Create animation
        anim = animation.FuncAnimation(fig, draw_frame, 
                                      frames=range(self.max_time + 1),
                                      interval=500, repeat=True)
        
        if save_path:
            Writer = animation.writers['pillow']
            writer = Writer(fps=2, metadata=dict(artist='ASP Warehouse Planner'))
            anim.save(save_path, writer=writer)
            print(f"Animation saved to {save_path}")
        else:
            plt.show()
        
        return anim


def main():
    parser = argparse.ArgumentParser(
        description='Visualize ASP Warehouse Planner solutions')
    parser.add_argument('--instance', '-i', required=True,
                       help='Instance file (.lp)')
    parser.add_argument('--solution', '-s', required=True,
                       help='Solution file with occurs predicates')
    parser.add_argument('--output', '-o',
                       help='Output file for animation (e.g., animation.gif)')
    
    args = parser.parse_args()
    
    viz = WarehouseVisualizer(args.instance, args.solution)
    viz.parse_instance()
    viz.parse_solution()
    viz.visualize(save_path=args.output)


if __name__ == '__main__':
    main()
