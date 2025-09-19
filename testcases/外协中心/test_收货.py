from testcases import *


def test_收货(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.外协中心_订单收货.收货()

