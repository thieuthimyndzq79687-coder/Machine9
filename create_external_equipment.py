
#!/usr/bin/env python3
"""Script để tạo bảng external_equipment và thêm 30 bản ghi mẫu"""

import os
import sys
from main import app
from database import db
import models

def create_external_equipment_data():
    """Tạo 30 bản ghi thiết bị bên ngoài"""
    
    with app.app_context():
        try:
            # Tạo bảng nếu chưa tồn tại
            db.create_all()
            print("✅ Đã tạo bảng external_equipment")
            
            # Kiểm tra xem đã có dữ liệu chưa
            existing_count = models.ExternalEquipment.query.count()
            if existing_count > 0:
                print(f"⚠️ Đã có {existing_count} bản ghi trong bảng external_equipment")
                response = input("Bạn có muốn xóa dữ liệu cũ và tạo mới? (y/N): ")
                if response.lower() == 'y':
                    models.ExternalEquipment.query.delete()
                    db.session.commit()
                    print("🗑️ Đã xóa dữ liệu cũ")
                else:
                    print("❌ Hủy bỏ thao tác")
                    return
            
            # Tạo 30 bản ghi thiết bị bên ngoài
            external_equipments = []
            
            equipment_data = [
                ("EXT-001", "Máy tiện FANUC CNC-01"),
                ("EXT-002", "Máy phay DMG MORI-01"),
                ("EXT-003", "Máy khoan cột HITACHI-01"),
                ("EXT-004", "Máy ép thủy lực KOMATSU-01"),
                ("EXT-005", "Máy hàn robot KAWASAKI-01"),
                ("EXT-006", "Máy cắt laser TRUMPF-01"),
                ("EXT-007", "Máy dập kim loại AIDA-01"),
                ("EXT-008", "Máy mài tròn OKAMOTO-01"),
                ("EXT-009", "Máy tiện CNC MAZAK-01"),
                ("EXT-010", "Máy phay CNC HAAS-01"),
                ("EXT-011", "Máy khoan radial WEIFANG-01"),
                ("EXT-012", "Máy cưa băng BEHRINGER-01"),
                ("EXT-013", "Máy tiện ren TAKISAWA-01"),
                ("EXT-014", "Máy phay vạn năng BRIDGEPORT-01"),
                ("EXT-015", "Máy mài phẳng CHEVALIER-01"),
                ("EXT-016", "Máy ép kiểu C AMADA-01"),
                ("EXT-017", "Máy hàn MIG LINCOLN-01"),
                ("EXT-018", "Máy cắt plasma HYPERTHERM-01"),
                ("EXT-019", "Máy uốn ống SCHWARZE-01"),
                ("EXT-020", "Máy tiện lớn JOHNFORD-01"),
                ("EXT-021", "Máy phay 5 trục DMU-01"),
                ("EXT-022", "Máy EDM MITSUBISHI-01"),
                ("EXT-023", "Máy gia công trung tâm OKUMA-01"),
                ("EXT-024", "Máy tiện CNC DOOSAN-01"),
                ("EXT-025", "Máy mài centerless MICRON-01"),
                ("EXT-026", "Máy hàn TIG MILLER-01"),
                ("EXT-027", "Máy cắt tôn SALVAGNINI-01"),
                ("EXT-028", "Máy dập thuỷ lực SCHULER-01"),
                ("EXT-029", "Máy phay CNC MAKINO-01"),
                ("EXT-030", "Máy tiện tự động CITIZEN-01")
            ]
            
            for code, name in equipment_data:
                equipment = models.ExternalEquipment(
                    code=code,
                    name=name
                )
                external_equipments.append(equipment)
            
            # Thêm vào database
            db.session.add_all(external_equipments)
            db.session.commit()
            
            print(f"✅ Đã tạo thành công {len(external_equipments)} bản ghi thiết bị bên ngoài!")
            
            # Hiển thị một số bản ghi mẫu
            print("\n📋 Một số bản ghi đã tạo:")
            sample_records = models.ExternalEquipment.query.limit(5).all()
            for record in sample_records:
                print(f"  - ID: {record.id}, Mã: {record.code}, Tên: {record.name}")
            print(f"  ... và {len(external_equipments) - 5} bản ghi khác")
            
        except Exception as e:
            db.session.rollback()
            print(f"❌ Lỗi khi tạo dữ liệu: {e}")
            sys.exit(1)

if __name__ == "__main__":
    print("🚀 Bắt đầu tạo dữ liệu thiết bị bên ngoài...")
    create_external_equipment_data()
    print("🎉 Hoàn thành!")
