from testcases import *


def test_销售发货(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.销售管理_设置转工艺流程.自动转()

