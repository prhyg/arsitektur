import os

import math

import pytest

from diffdrive.kinematics import forward, integrate_pose, inverse

L = 0.30  # jarak antar-roda (m)


def test_maju_lurus():
    v, w = forward(0.5, 0.5, L)
    assert v == pytest.approx(0.5)
    assert w == pytest.approx(0.0)


def test_putar_di_tempat():
    v, w = forward(-0.15, 0.15, L)
    assert v == pytest.approx(0.0)
    assert w == pytest.approx(1.0)


def test_integrasi_seperempat_lingkaran():
    x = y = th = 0.0
    for _ in range(1000):  # w = pi/2 rad/s selama 1 s
        x, y, th = integrate_pose(x, y, th, 0.0, math.pi / 2, 0.001)
    assert th == pytest.approx(math.pi / 2, abs=1e-6)


def test_inverse_kebalikan_forward():
    vl, vr = inverse(0.4, 0.8, L)
    v, w = forward(vl, vr, L)
    assert (v, w) == (pytest.approx(0.4), pytest.approx(0.8))

from diffdrive.kinematics import odometry_from_ticks


def test_odometry_lurus():
    dx, dy, theta = odometry_from_ticks(
        25, 25, 100, 0.1, 0.5
    )

    assert dx == pytest.approx(0.1570796)
    assert dy == pytest.approx(0.0)
    assert theta == pytest.approx(0.0)


def test_odometry_rotasi():
    dx, dy, theta = odometry_from_ticks(
        -10, 10, 100, 0.1, 0.5
    )

    assert dx == pytest.approx(0.0, abs=1e-10)
    assert dy == pytest.approx(0.0, abs=1e-10)
    assert theta > 0