from src.pages.block_storage_page import BlockStoragePage
import uuid

#공용 flow
def get_ready_page(e2e_driver, tab="bs"):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    if tab == "snap":
        page.click_snapshot_tab()
    elif tab == "sch":
        page.click_scheduler_tab()
    else:
        page.click_block_storage_tab()
    return page

def row_click_flow(e2e_driver, tab="bs", first=False):
    page = get_ready_page(e2e_driver, tab)
    if first:
        page.click_first_row()
    else:
        page.click_non_first_row()
    return page

random_name = f"{uuid.uuid8().hex[:8]}"

#TC-BS-E2E-001
def test_block_storage_menu_click(e2e_driver):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    
    assert page.check_block_storage_menu_element()

#TC-BS-E2E-002
def test_block_storage_list_check(e2e_driver):
    page = get_ready_page(e2e_driver)
    
    assert page.check_block_storage_list_page_element()
    
#TC-BS-E2E-003
def test_block_storage_create_check(e2e_driver):
    page = get_ready_page(e2e_driver)
    page.click_block_storage_create()
    
    assert page.check_block_storage_create_element()

#TC-BS-E2E-004
def test_block_storage_create(e2e_driver):
    page = get_ready_page(e2e_driver)
    page.click_block_storage_create()
    target_name = page.get_name_input_value()
    page.update_size_value("30")
    page.click_create_button()
    
    assert page.response_create_block_storage(target_name), f"목록에서 {target_name}을 찾을 수 없습니다."

#TC-BS-E2E-005
def test_block_storage_img_create(e2e_driver):
    page = get_ready_page(e2e_driver)
    page.click_block_storage_create()
    target_name = page.get_name_input_value()
    page.select_disk_type_image()
    page.click_create_button()
    
    assert page.response_create_block_storage(target_name), f"목록에서 {target_name}을 찾을 수 없습니다."

#TC-BS-E2E-006
def test_block_storage_snapshot_create(e2e_driver):
    page = get_ready_page(e2e_driver)
    page.click_block_storage_create()
    target_name = page.get_name_input_value()
    page.select_disk_type_snapshot()
    page.click_create_button()
    
    assert page.response_create_block_storage(target_name), f"목록에서 {target_name}을 찾을 수 없습니다."

#TC-BS-E2E-007
def test_block_storage_size_validation(e2e_driver):
    page = get_ready_page(e2e_driver)
    page.click_block_storage_create()
    page.update_size_value("1")
    expected_msg = "10 이상 값을 입력해야 합니다"
    assert page.verify_size_helper_text(expected_msg), f"경고 메시지 미노출: {expected_msg}"
    
    page.select_disk_type_image()
    page.update_size_value("1")
    expected_msg = "30 이상 값을 입력해야 합니다."
    assert page.verify_size_helper_text(expected_msg), f"경고 메시지 미노출: {expected_msg}"
    
#TC-BS-E2E-008
def test_block_storage_duplicate_name(e2e_driver):
    
    page = get_ready_page(e2e_driver)
    page.click_block_storage_create()
    page.update_name_value("team4-blockstorage")
    page.click_create_button()
    
    assert not page.response_create_block_storage("team4-blockstorage"), "중복 이름으로 생성 되었습니다."

#TC-BS-E2E-009
def test_missing_block_storage_field(e2e_driver):
    page = get_ready_page(e2e_driver)
    page.click_block_storage_create()
    page.update_name_value("")
    
    assert page.check_create_button_disabled(), "이름을 입력하지 않았는데 생성 버튼이 클릭 가능한 상태입니다."

#TC-BS-E2E-010
def test_block_storage_create_cancel(e2e_driver):
    page = get_ready_page(e2e_driver)
    page.click_block_storage_create()
    page.click_cancel_button()
    
    assert "new" not in page.current_url(), f"취소 후에도 생성페이지에 있습니다: {page.current_url}"

#TC-BS-E2E-011
def test_block_storage_detail_page_check(e2e_driver):
    page = row_click_flow(e2e_driver,first=True)
    
    assert page.check_block_storage_detail_page_element(), "삭제, 수정, 스냅샷 생성버튼 노출되지 않음"

#TC-BS-E2E-012
def test_block_storage_chain_snapshot(e2e_driver):
    page = row_click_flow(e2e_driver,first=True)
    id = page.get_first_snapshot_id()
    page.click_first_row()
    
    assert id in page.current_url(), f"url에 id가 포함되어있지 않습니다: {page.current_url}"

#TC-BS-E2E-013
def test_block_storage_chain_vm(e2e_driver):
    page = row_click_flow(e2e_driver,first=True)
    href = page.get_vm_id()
    page.click_vm_link()
    
    assert href in page.current_url(), f"url에 href 내용이 포함되어있지 않습니다: {page.current_url}"

#TC-BS-E2E-014
def test_block_storage_detail_page_snapshot_create(e2e_driver):
    page = row_click_flow(e2e_driver,first=True)
    page.click_snapshot_create()
    name = page.get_snapshot_name_input_value()
    page.click_create_button()
    
    assert page.wait_table_not_contains(name)

#TC-BS-E2E-016
def test_block_storage_edit_element_check(e2e_driver):
    page = row_click_flow(e2e_driver,first=True)
    page.click_edit_button()

    assert page.check_block_storage_edit_element()

#TC-BS-E2E-017
def test_block_storage_edit(e2e_driver):
    page = row_click_flow(e2e_driver)
    page.click_edit_button()
    name = page.update_name_value(random_name)
    page.click_edit_save_button()
    actual_name = page.get_detail_name_text()

    assert actual_name == name, f"수정시 입력한 이름과 불일치합니다. 기대값: {name}, 실제값: {actual_name}"

#TC-BS-E2E-018
def test_block_storage_edit_cancel(e2e_driver):
    page = row_click_flow(e2e_driver)
    page.click_edit_button()
    page.click_cancel_button()
    
    assert "edit" not in page.current_url(), f"취소 후에도 수정페이지에 있습니다: {page.current_url}"

#TC-BS-E2E-019
def test_block_storage_delete(e2e_driver):
    page = row_click_flow(e2e_driver,first=True)
    name = page.get_detail_name_text()
    page.click_delete_button()
    page.click_modal_delete_button()
    alert_msg = page.get_alert_message()
    
    if alert_msg:
        assert "연결된 가상머신이 있습니다" in alert_msg
    else:
        assert page.table_list(name), f"삭제 알럿도 없고 목록에 {name}이 남아있습니다."

#TC-BS-E2E-020
def test_block_storage_delete_cancel(e2e_driver):
    page = row_click_flow(e2e_driver)
    before_url = e2e_driver.current_url
    page.click_delete_button()
    page.click_cancel_button()
    after_url = e2e_driver.current_url
    
    assert before_url == after_url, f"URL이 변경되었습니다. 이전: {before_url}, 이후: {after_url}"

#✅스냅샷
#TC-BS-E2E-021
def test_snapshot_list_check(e2e_driver):
    page = get_ready_page(e2e_driver, "snap")
    
    assert page.check_snapshot_list_page_element()

#TC-BS-E2E-022
def test_snapshot_create_check(e2e_driver):
    page = get_ready_page(e2e_driver, "snap")
    page.click_snapshot_create()
    
    assert page.check_snapshot_create_element()

#TC-BS-E2E-023
def test_snapshot_create(e2e_driver):
    page = get_ready_page(e2e_driver, "snap")
    page.click_snapshot_create()
    target_name = page.get_name_input_value()
    page.select_first_block_storage()
    page.click_create_button()
    
    assert page.response_create_block_storage(target_name), f"목록에서 {target_name}을 찾을 수 없습니다."

#TC-BS-E2E-024
def test_snapshot_duplicate_name(e2e_driver):
    page = get_ready_page(e2e_driver, "snap")
    page.click_snapshot_create()
    page.update_name_value("snapshot-a03411")
    page.select_first_block_storage()
    page.click_create_button()
    
    assert not page.response_create_block_storage("snapshot-a03411"), "중복 이름으로 생성 되었습니다."

#TC-BS-E2E-025
def test_missing_snapshot_field(e2e_driver):
    page = get_ready_page(e2e_driver, "snap")
    page.click_snapshot_create()
    page.update_name_value("")
    
    assert page.wait_url_contains("snapshot/new"), "생성 페이지에 머물러야 합니다."

#TC-BS-E2E-026
def test_snapshot_create_cancel(e2e_driver):
    page = get_ready_page(e2e_driver, "snap")
    page.click_snapshot_create()
    page.click_cancel_button()
    
    assert "new" not in page.current_url(), f"취소 후에도 생성페이지에 있습니다: {page.current_url}"

#TC-BS-E2E-027
def test_snapshot_detail_page_check(e2e_driver):
    page = row_click_flow(e2e_driver, "snap")

    assert page.check_detail_page_element(), "삭제, 수정버튼 노출되지 않음"

#TC-BS-E2E-028
def test_snapshot_chain_block_storage(e2e_driver):
    page = row_click_flow(e2e_driver, "snap", True)
    href = page.get_target_href()
    page.click_link_element()
    
    assert href in page.current_url(), f"url에 href 내용이 포함되어있지 않습니다: {page.current_url}"

#TC-BS-E2E-030
def test_snapshot_edit_element_check(e2e_driver):
    page = row_click_flow(e2e_driver, "snap", True)
    page.click_edit_button()

    assert page.check_snapshot_edit_element()

#TC-BS-E2E-031
def test_snapshot_edit(e2e_driver):
    page = row_click_flow(e2e_driver, "snap")
    page.click_edit_button()
    name = page.update_name_value(random_name)
    page.click_edit_save_button()
    actual_name = page.get_detail_name_text()
    assert actual_name == name, f"수정시 입력한 이름과 불일치합니다. 기대값: {name}, 실제값: {actual_name}"

#TC-BS-E2E-032
def test_snapshot_edit_cancel(e2e_driver):
    page = row_click_flow(e2e_driver, "snap")
    page.click_edit_button()
    page.click_cancel_button()
    assert "edit" not in page.current_url(), f"취소 후에도 수정페이지에 있습니다: {page.current_url}"
    
#TC-BS-E2E-033
def test_snapshot_delete(e2e_driver):
    page = row_click_flow(e2e_driver, "snap")
    name = page.get_detail_name_text()
    page.click_delete_button()
    page.click_modal_delete_button()
    
    assert page.table_list(name) != name, "삭제 실패하였습니다."

#TC-BS-E2E-034
def test_snapshot_delete_cancel(e2e_driver):
    page = row_click_flow(e2e_driver, "snap")
    before_url = e2e_driver.current_url
    page.click_delete_button()
    page.click_cancel_button()
    after_url = e2e_driver.current_url
    assert before_url == after_url, f"URL이 변경되었습니다. 이전: {before_url}, 이후: {after_url}"
    
#✅스케줄러
#TC-BS-E2E-035
def test_scheduler_list_check(e2e_driver):
    page = get_ready_page(e2e_driver, "sch")
    
    assert page.check_scheduler_list_page_element()

#TC-BS-E2E-036
def test_scheduler_create_check(e2e_driver):
    page = get_ready_page(e2e_driver, "sch")
    page.click_scheduler_create()
    
    assert page.check_scheduler_create_element()

#TC-BS-E2E-037
def test_scheduler_create(e2e_driver):
    page = get_ready_page(e2e_driver, "sch")
    page.click_scheduler_create()
    target_name = page.get_name_input_value()
    page.select_first_block_storage()
    page.click_create_button()
    
    assert page.response_create_block_storage(target_name), f"목록에서 {target_name}을 찾을 수 없습니다."

#TC-BS-E2E-038
def test_scheduler_duplicate_name(e2e_driver):
    page = get_ready_page(e2e_driver, "sch")
    page.click_scheduler_create()
    page.update_name_value("team4-scheduler")
    page.select_first_block_storage()
    page.click_create_button()
    
    assert not page.response_create_block_storage("team4-scheduler"), "중복 이름으로 생성 되었습니다."

#TC-BS-E2E-039
def test_missing_scheduler_field(e2e_driver):
    page = get_ready_page(e2e_driver, "sch")
    page.click_scheduler_create()
    page.update_name_value("")
    page.click_create_button()
    
    assert page.wait_url_contains("snapshot-scheduler/new"), "생성 페이지에 머물러야 합니다."

#TC-BS-E2E-040
def test_scheduler_cron(e2e_driver):
    page = get_ready_page(e2e_driver, "sch")
    page.click_scheduler_create()
    page.select_first_block_storage()
    page.update_cron_value("2 24 * * * * * *")
    page.click_create_button()
    expected_msg = "유효하지 않은 Cron 표현식입니다"
    actual_msg = page.get_cron_error_text()
    
    assert expected_msg in actual_msg, f"에러 문구가 일치하지 않습니다. 실제 문구: {actual_msg}"

#TC-BS-E2E-041
def test_scheduler_create_cancel(e2e_driver):
    page = get_ready_page(e2e_driver, "sch")
    page.click_scheduler_create()
    page.click_cancel_button()
    
    assert "new" not in page.current_url(), f"취소 후에도 생성페이지에 있습니다: {page.current_url}"

#TC-BS-E2E-042
def test_snapshot_detail_page_check(e2e_driver):
    page = row_click_flow(e2e_driver, "sch", True)

    assert page.check_detail_page_element(), "삭제, 수정버튼 노출되지 않음"

#TC-BS-E2E-043
def test_scheduler_chain_block_storage(e2e_driver):
    page = row_click_flow(e2e_driver, "sch", True)
    href = page.get_target_href()
    page.click_link_element()
    
    assert href in page.current_url(), f"url에 href 내용이 포함되어있지 않습니다: {page.current_url}"

#TC-BS-E2E-045
def test_scheduler_edit_element_check(e2e_driver):
    page = row_click_flow(e2e_driver, "sch", True)
    page.click_edit_button()

    assert page.check_scheduler_edit_element()

#TC-BS-E2E-046
def test_scheduler_edit(e2e_driver):
    page = row_click_flow(e2e_driver, "sch")
    page.click_edit_button()
    
    name = page.update_name_value(random_name)
    cron = page.update_cron_value("2 4 * * *")
    max_snapshot = page.update_snapshot_value("10")
    
    page.click_edit_save_button()
    actual_name = page.get_detail_name_text()
    actual_max_snapshot = page.get_detail_max_snapshot_text()
    actual_cron = page.get_detail_cron_text()
    
    assert actual_name == name and actual_max_snapshot == max_snapshot and actual_cron == cron,\
    f"수정시 입력한 값과 불일치합니다. 기대값: {name,max_snapshot,cron}, 실제값: {actual_name,actual_max_snapshot,actual_cron}"

#TC-BS-E2E-047
def test_scheduler_edit_cancel(e2e_driver):
    page = row_click_flow(e2e_driver, "sch")
    page.click_edit_button()
    page.click_cancel_button()
    
    assert "edit" not in page.current_url(), f"취소 후에도 수정페이지에 있습니다: {page.current_url}"
    
#TC-BS-E2E-048
def test_scheduler_delete(e2e_driver):
    page = row_click_flow(e2e_driver, "sch")
    name = page.get_detail_name_text()
    page.click_delete_button()
    page.click_modal_delete_button()
    
    assert page.table_list(name), f"삭제 실패: 목록에 {name}이 여전히 존재합니다."

#TC-BS-E2E-049
def test_scheduler_delete_cancel(e2e_driver):
    page = row_click_flow(e2e_driver, "sch")
    before_url = e2e_driver.current_url
    page.click_delete_button()
    page.click_cancel_button()
    after_url = e2e_driver.current_url
    
    assert before_url == after_url, f"URL이 변경되었습니다. 이전: {before_url}, 이후: {after_url}"
