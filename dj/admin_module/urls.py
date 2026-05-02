from django.urls import path

import admin_module.controllers.admin
from admin_module.controllers import index, admin

urlpatterns = [
    path("", index.index, name="index"),
    path("admin/login", index.login, name="login"),
    path("admin/logout", index.logout, name="logout"),
    path("admin/getInfo", index.getInfo, name="getInfo"),
    path("admin/getMenu", index.getMenu, name="getMenu"),
    path("admin/uploadPic", index.uploadPic, name="uploadPic"),
    path("admin/uploadFile", index.uploadFile, name="uploadFile"),
    path("admin/getVersion", index.getVersion, name="getVersion"),
    path("admin/changePwd", index.changePwd, name="changePwd"),

    path("admin/getGroupTree", index.getGroupTree, name="getGroupTree"),
    path("admin/getMenuTree", index.getMenuTree, name="getMenuTree"),
    path("admin/getDownloadCateTree", index.getDownloadCateTree, name="getdownloadCateTree"),
    path("admin/getNewsCateTree", index.getNewsCateTree, name="getNewsCateTree"),
    path("admin/getProductCateTree", index.getProductCateTree, name="getProductCateTree"),
    path("admin/getVideoCateTree", index.getVideoCateTree, name="getVideoCateTree"),
    path("admin/getBannerCateTree", index.getBannerCateTree, name="getBannerCateTree"),

    path("admin/admin/getList", admin.getList, name="admin.getList"),
    path("admin/admin/getAll", admin.getAll, name="admin.getAll"),
    path("admin/admin/getOne", admin.getOne, name="admin.getOne"),
    path("admin/admin/add", admin.add, name="admin.add"),
    path("admin/admin/save", admin.save, name="admin.save"),
    path("admin/admin/delete", admin.delete, name="admin.delete"),
]
