import pytest
from src.pages.cluster_page import ClusterPage, _rand
from src.pages.compute_dashboard_page import ComputeDashboardPage
from src.utils.locator import ComputeDashboardLocator as L


def test_cluster_create_edit_delete_flow(e2e_driver):
    page = ClusterPage(e2e_driver)

    # 1) 가상 클러스터 목록 진입
    page.go_cluster_list()

    # 2) 생성
    name = _rand("ui-cluster")
    page.create_cluster(name)
    page.assert_name_visible(name)

    # 3) 수정
    new_name = name + "-edit"
    page.rename_cluster(new_name)
    page.assert_name_visible(new_name)

    # 4) 삭제
    page.delete_cluster()
    page.assert_not_in_list(new_name)

def test_compute_dashboard_tabs_show_graph_containers(e2e_driver):
    page = ComputeDashboardPage(e2e_driver).go_dashboard()

    # 기본 GPU 탭 컨테이너 노출 확인
    assert page.assert_default_gpu_tab()

    # 각 탭 클릭 시 해당 컨테이너 노출 확인
    assert page.click_tab_and_assert_container(L.TAB_CPU, L.CPU_CONTAINER)
    assert page.click_tab_and_assert_container(L.TAB_MEMORY, L.MEMORY_CONTAINER)
    assert page.click_tab_and_assert_container(L.TAB_NETWORK, L.NETWORK_CONTAINER)
    assert page.click_tab_and_assert_container(L.TAB_STORAGE, L.STORAGE_CONTAINER)