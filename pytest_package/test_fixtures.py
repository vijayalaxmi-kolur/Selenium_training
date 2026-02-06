import pytest


# @pytest.fixture()
# def greet():
#     print('good morning')
#
#
# def test_login(greet):
#     print('login executing')
#
# def test_logout(greet):
#     print('logout executing')

#------------------------------------------------------------------------------------------------------------------------

# @pytest.fixture(autouse=True)
# def greet():
#     print('hello')
#
# def test_login():
#     print('logged in')
#
# def test_logout():
#     print('logged out')
#

# test_fixtures.py::test_login hello
# logged in
# PASSED
# test_fixtures.py::test_logout hello
# logged out
# PASSED




#---------------------------------------------------------------------------------------------------------------------

# @pytest.fixture(autouse=True,scope='class')
# def greet():
#     print('good morning')
#
# class TestSample:
#     def test_login(self):
#         print('logged in')
#
#     def test_logout(self):
#         print('logged out')
#
# test_fixtures.py::TestSample::test_login good morning
# logged in
# PASSED
# test_fixtures.py::TestSample::test_logout logged out
# PASSED
#
