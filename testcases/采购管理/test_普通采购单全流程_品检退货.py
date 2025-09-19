from testcases import *


def test_普通采购单_新增_接收_发货_收货_品检_退货_入库_补货_补货入库(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.采购管理_设置订单流程.直接入库()
    # my_page_中模网.采购管理_设置采购审批流程.无审批确认()
    采购订单号 = my_page_中模网.采购管理_新增订单.新增订单(数量=1, 物料类别="成品采购", 供应商="外协测试A", 采购类型="普通采购订单")
    my_page_外协测试A = PageIns.使用new_context登录并返回实例化的page(new_context, "外协测试A")[0]
    # my_page_外协测试A.销售管理_设置接收流程.不走内部()
    # my_page_外协测试A.销售管理_设置发货流程.不使用发货计划()
    my_page_外协测试A.销售管理_订单列表.接收(采购订单号)
    发货单号 = my_page_外协测试A.销售管理_待发货列表.批量发货(采购订单号, 物料类型="成品")
    my_page_外协测试A.page.wait_for_timeout(2_000)
    my_page_中模网.page.bring_to_front()
    my_page_中模网.采购管理_收货列表.收货(发货单号)
    my_page_中模网.采购管理_待品检.检验_退货_特采_合格(采购订单号)
    退货单号 = my_page_中模网.采购管理_品检记录.退货(采购订单号)
    my_page_中模网.采购管理_待入库列表.申请入库(采购订单号)
    my_page_外协测试A.page.bring_to_front()
    补货单号 = my_page_外协测试A.销售管理_需方退货单.补货(采购订单号)
    my_page_外协测试A.page.wait_for_timeout(2_000)
    my_page_外协测试A.page.close()
    my_page_中模网.采购管理_收货列表.收货(补货单号)
    my_page_中模网.采购管理_待品检.检验_合格(采购订单号)
    my_page_中模网.采购管理_待入库列表.申请入库(采购订单号)
    my_page_中模网.page.close()





