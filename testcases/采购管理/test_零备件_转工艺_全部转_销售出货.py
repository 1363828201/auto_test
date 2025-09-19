from testcases import *


def test_零备件_转工艺_部分转(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    # my_page_中模网.采购管理_设置订单流程.收货_品检_入库()
    # my_page_中模网.采购管理_设置采购审批流程.无审批确认()
    采购订单号 = my_page_中模网.采购管理_新增订单.新增订单(数量=1, 物料类别="零备件采购", 供应商="外协测试A", 采购类型="普通采购订单")
    my_page_外协测试A = PageIns.使用new_context登录并返回实例化的page(new_context, "外协测试A")[0]
    # my_page_外协测试A.销售管理_设置接收流程.不走内部()
    # my_page_外协测试A.销售管理_设置发货流程.不使用发货计划()
    my_page_外协测试A.销售管理_设置转工艺流程.自动转()
    my_page_外协测试A.销售管理_订单列表.接收(采购订单号)
    my_page_外协测试A.工艺管理_待转销售单.全部转工艺单(采购订单号)
    工艺流程信息 = dict(设置工艺流程1="3")
    my_page_外协测试A.工艺管理_发布订单.发布订单(明细数量=1, 工艺流程=工艺流程信息, 内部加工方="外协测试A")
    for i in range(len(工艺流程信息)):
        my_page_外协测试A.工艺管理_新增接收.接收(采购订单号)
        my_page_外协测试A.工艺管理_新增移交.移交(采购订单号)
    my_page_外协测试A.工艺管理_新增验收.验收(采购订单号)
    my_page_外协测试A.销售管理_待发货列表.批量发货(采购订单号)
    my_page_外协测试A.page.wait_for_timeout(2_000)
    my_page_中模网.page.bring_to_front()
    my_page_中模网.采购管理_收货列表.收货(采购订单号)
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






