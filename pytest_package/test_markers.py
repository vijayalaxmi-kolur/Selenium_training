#custom markers

import pytest
# @pytest.mark.sanity
# def test_login():
#     print('login executed')
#
# @pytest.mark.smoke
# def test_signin():
#     print('signin executed')
#
# @pytest.mark.regression
# def test_logout():
#     print('logout executed')

# pytest test_markers.py -vs -m='smoke'
#collected 3 items / 2 deselected / 1 selected
#test_markers.py::test_signin signin executed
#PASSED

# pytest test_markers.py -vs -m='smoke or sanity'
# collected 3 items / 1 deselected / 2 selected
# test_markers.py::test_login login executed
# PASSED
# test_markers.py::test_signin signin executed
# PASSED
# @pytest.mark.sanity
# class TestSample:
#
#     def test_login(self):
#         print('login executed')
#
#     def test_sign_up(self):
#         print('sign up executed')
#
#     def test_log_out(self):
#         print('logout executed')

# pytest test_markers.py -vs -m='sanity'
# test_markers.py::TestSample::test_login login executed
# PASSED
# test_markers.py::TestSample::test_sign_up sign up executed
# PASSED
# test_markers.py::TestSample::test_log_out logout executed
# PASSED


#-----------------------------------------------------------------------------------------------

#INBUILT MARKERS

#1)skip marker:

# class TestSample:
#     @pytest.mark.skip
#     def test_login(self):
#         print('login executed')
#
#     @pytest.mark.skip(reason='signed in already')
#     def test_sign_up(self):
#         print('signup executed')
#
#     def test_logout(self):
#         print('logout executed')

# test_markers.py::TestSample::test_login SKIPPED (unconditional skip)
# test_markers.py::TestSample::test_sign_up SKIPPED (signed in already)
# test_markers.py::TestSample::test_logout logout executed
# PASSED

#2)skipif

# class TestSample:
#     @pytest.mark.skipif(10%2==1, reason="not implemented")
#     def test_login(self):
#         print('login executed')
#
#     @pytest.mark.skipif(100%2==0,reason='signed in already')
#     def test_sign_up(self):
#         print('signup executed')
#
#
#     @pytest.mark.skipif(True,reason='logged out already')
#     def test_logout(self):
#         print('logout executed')


# test_markers.py::TestSample::test_login login executed
# PASSED
# test_markers.py::TestSample::test_sign_up SKIPPED (signed in already)
# test_markers.py::TestSample::test_logout SKIPPED (logged out already)

#---------------------------------------------------------------------------------------------------------------------------


#3)parametrize markers

# @pytest.mark.parametrize("a,b",[(1,2)])
# def test_add(a,b):
#     print(a+b)

# test_markers.py::test_add[1-2] 3
# PASSED

# @pytest.mark.parametrize("a,b",[(1,3),(2,6),(4,6),(9,5)])
# def test_add(a,b):
#     print(a+b)


# test_markers.py::test_add[1-3] 4
# PASSED
# test_markers.py::test_add[2-6] 8
# PASSED
# test_markers.py::test_add[4-6] 10
# PASSED
# test_markers.py::test_add[9-5] 14
# PASSED


#----------------------------------------------------------------------------------------------------------------------------

#4)XFAIL MARKER

# @pytest.mark.xfail
# def test_login():
#     raise Exception

#test_markers.py::test_login XFAIL


# @pytest.mark.xfail
# def test_logout():
#     print('logged out')
#
# test_markers.py::test_logout logged out
# XPASS