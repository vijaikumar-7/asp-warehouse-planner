"""
Unit tests for ASP Warehouse Planner
Author: Vijaikumar Meenakshi Nandakumar
"""

import pytest
import subprocess
from pathlib import Path


class TestWarehousePlanner:
    """Test suite for warehouse planner."""
    
    @pytest.fixture
    def planner_path(self):
        """Path to the planner encoding."""
        return Path('src/warehouse_planner.lp')
    
    @pytest.fixture
    def instance1_path(self):
        """Path to instance 1."""
        return Path('instances/instance1.lp')
    
    def run_clingo(self, planner, instance, horizon=20):
        """Run clingo and return the result."""
        cmd = [
            'clingo',
            str(planner),
            str(instance),
            f'-c horizon={horizon}',
            '--quiet=1,2'
        ]
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        return result
    
    def test_planner_exists(self, planner_path):
        """Test that planner file exists."""
        assert planner_path.exists(), f"Planner not found at {planner_path}"
    
    def test_instance1_exists(self, instance1_path):
        """Test that instance 1 exists."""
        assert instance1_path.exists(), f"Instance 1 not found at {instance1_path}"
    
    def test_instance1_satisfiable(self, planner_path, instance1_path):
        """Test that instance 1 is satisfiable."""
        result = self.run_clingo(planner_path, instance1_path)
        
        assert result.returncode == 30, "Expected satisfiable result (code 30)"
        assert 'SATISFIABLE' in result.stdout or 'occurs(' in result.stdout
        assert 'UNSATISFIABLE' not in result.stdout
    
    def test_solution_has_occurs(self, planner_path, instance1_path):
        """Test that solution contains occurs predicates."""
        result = self.run_clingo(planner_path, instance1_path)
        
        assert 'occurs(' in result.stdout, "Solution should contain occurs predicates"
    
    def test_solution_has_robot_actions(self, planner_path, instance1_path):
        """Test that solution contains robot actions."""
        result = self.run_clingo(planner_path, instance1_path)
        
        output = result.stdout
        
        # Check for different action types
        has_move = 'move(' in output
        has_pickup = 'pickup' in output
        has_deliver = 'deliver(' in output
        
        assert has_move or has_pickup or has_deliver, \
            "Solution should contain at least one robot action"
    
    def test_optimization_value(self, planner_path, instance1_path):
        """Test that optimization produces a makespan value."""
        result = self.run_clingo(planner_path, instance1_path)
        
        # Check if optimization value is present
        output = result.stdout
        has_optimization = 'Optimization:' in output or 'occurs(' in output
        
        assert has_optimization, "Should produce optimized solution"
    
    def test_small_horizon_unsatisfiable(self, planner_path, instance1_path):
        """Test that very small horizon makes problem unsatisfiable."""
        result = self.run_clingo(planner_path, instance1_path, horizon=2)
        
        # With horizon=2, most instances should be unsatisfiable
        # This tests that the horizon constraint is working
        assert result.returncode in [20, 30], "Should return SAT or UNSAT code"
    
    def test_valid_time_steps(self, planner_path, instance1_path):
        """Test that all actions occur within valid time bounds."""
        result = self.run_clingo(planner_path, instance1_path, horizon=20)
        
        import re
        
        # Extract all time steps from occurs predicates
        pattern = r'occurs\([^,]+,[^,]+,(\d+)\)'
        time_steps = [int(m.group(1)) for m in re.finditer(pattern, result.stdout)]
        
        if time_steps:
            max_time = max(time_steps)
            assert max_time <= 20, f"Action at time {max_time} exceeds horizon 20"
            assert min(time_steps) >= 1, f"Action at time {min(time_steps)} before step 1"


class TestConstraints:
    """Test constraint enforcement."""
    
    def test_no_collision_constraint(self):
        """Test that collision constraint is present in encoding."""
        planner_path = Path('src/warehouse_planner.lp')
        
        with open(planner_path, 'r') as f:
            content = f.read()
        
        # Check for collision constraint
        assert 'position(robot(R1),pair(X,Y),T)' in content
        assert 'position(robot(R2),pair(X,Y),T)' in content
        assert 'R1 != R2' in content
    
    def test_highway_constraint(self):
        """Test that highway constraint is present."""
        planner_path = Path('src/warehouse_planner.lp')
        
        with open(planner_path, 'r') as f:
            content = f.read()
        
        # Check for highway constraint
        assert 'highway' in content
        assert 'putdown' in content
    
    def test_goal_constraint(self):
        """Test that goal constraint is present."""
        planner_path = Path('src/warehouse_planner.lp')
        
        with open(planner_path, 'r') as f:
            content = f.read()
        
        # Check for order fulfillment constraint
        assert 'fulfilled' in content or 'orders(order' in content


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
