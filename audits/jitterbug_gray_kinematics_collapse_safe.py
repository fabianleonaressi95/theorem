"""Collapse-safe Jitterbug continuation API.

The implementation is defined in jitterbug_gray_kinematics to share its
constraint geometry and avoid divergent copies.
"""
from audits.jitterbug_gray_kinematics import jitterbug_path_collapse_safe

__all__ = ["jitterbug_path_collapse_safe"]
