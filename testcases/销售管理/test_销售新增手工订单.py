from testcases import *


def test_销售新增手工订单(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    销售单号 = my_page_中模网.销售管理_手工订单列表.新增手工订单(数量=1, 销售类型="成品", 客户名称="金达电子")
    my_page_中模网.销售管理_手工订单列表.转内部订单(销售单号)
    # my_page_中模网.销售管理_内部订单列表.生成生产任务单(销售单号)
    my_page_中模网.销售管理_待发货列表.批量发货(销售单号, 物料类型="成品")

