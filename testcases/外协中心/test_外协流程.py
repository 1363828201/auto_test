from testcases import *


def test_外协流程(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.外协中心_设置外协流程.接收收货()

