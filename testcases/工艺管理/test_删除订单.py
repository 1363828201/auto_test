from testcases import *


def test_工艺订单的新建(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.工艺管理_订单列表.删除工艺订单("auto")

