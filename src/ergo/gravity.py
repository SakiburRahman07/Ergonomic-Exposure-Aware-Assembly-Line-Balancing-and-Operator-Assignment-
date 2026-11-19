"""Pitch correction (proposal v3 s5b). Sensor frame: x right, y down, z forward. World: x right, y up, z toward camera.
v_w = R(alpha) v_c, R = Rx(180deg - alpha). Operator faces the camera => forward lean = +z_w."""
import numpy as np


def R(alpha_deg):
    a = np.deg2rad(alpha_deg)
    return np.array([[1, 0, 0], [0, -np.cos(a), -np.sin(a)], [0, np.sin(a), -np.cos(a)]])


def to_world(pos_c, alpha_deg):
    return pos_c @ R(alpha_deg).T


def to_sensor(pos_w, alpha_deg):
    return pos_w @ R(alpha_deg)


def trunk_flex_lat_deg(neck_w, pelvis_w):
    v = neck_w - pelvis_w
    return np.degrees(np.arctan2(v[..., 2], v[..., 1])), np.degrees(np.arctan2(v[..., 0], v[..., 1]))
