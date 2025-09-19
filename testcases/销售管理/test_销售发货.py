from testcases import *


def test_销售发货(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "外协测试A")[0]
    my_page_中模网.销售管理_待发货列表.批量发货(物料类型="原材料")

