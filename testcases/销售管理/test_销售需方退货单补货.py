from testcases import *


def test_采购品检记录退货(new_context):
    my_page_外协测试A = PageIns.使用new_context登录并返回实例化的page(new_context, "外协测试A")[0]
    my_page_外协测试A.销售管理_需方退货单.补货()
