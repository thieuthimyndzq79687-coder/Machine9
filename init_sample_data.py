#!/usr/bin/env python3
"""Script to initialize sample data for the Equipment Maintenance Inspection System"""

import os
import sys
from main import app
from database import db
import models
from datetime import datetime, timedelta

def init_sample_data():
    """Initialize sample data for departments, users, machine types, equipment, and criteria"""
    
    with app.app_context():
        try:
            # Create all tables
            db.create_all()
            print("✅ Database tables created")
            
            # Check if data already exists
            if models.User.query.count() > 0:
                print("⚠️ Sample data already exists")
                return
            
            # 1. Create Departments
            print("\n📁 Creating departments...")
            dept_sx_a = models.Department(code="SX-A", name="Xưởng Sản Xuất A", description="Phân xưởng sản xuất chính")
            dept_sx_b = models.Department(code="SX-B", name="Xưởng Sản Xuất B", description="Phân xưởng sản xuất phụ")
            dept_kt = models.Department(code="KT", name="Phòng Kỹ Thuật", description="Phòng kỹ thuật và bảo trì")
            
            db.session.add_all([dept_sx_a, dept_sx_b, dept_kt])
            db.session.commit()
            print(f"  ✓ Created {models.Department.query.count()} departments")
            
            # 2. Create Users
            print("\n👥 Creating users...")
            admin = models.User(username="admin", full_name="Quản Trị Viên", role="admin")
            admin.set_password("admin123")
            
            user_sx_a = models.User(username="user_sx_a", full_name="Nhân viên Xưởng A", role="user", department_id=dept_sx_a.id)
            user_sx_a.set_password("123456")
            
            user_sx_b = models.User(username="user_sx_b", full_name="Nhân viên Xưởng B", role="user", department_id=dept_sx_b.id)
            user_sx_b.set_password("123456")
            
            user_kt = models.User(username="user_kt", full_name="Nhân viên Kỹ Thuật", role="user", department_id=dept_kt.id)
            user_kt.set_password("123456")
            
            db.session.add_all([admin, user_sx_a, user_sx_b, user_kt])
            db.session.commit()
            print(f"  ✓ Created {models.User.query.count()} users")
            print("    - admin / admin123 (Admin)")
            print("    - user_sx_a / 123456 (Xưởng A)")
            print("    - user_sx_b / 123456 (Xưởng B)")
            print("    - user_kt / 123456 (Kỹ Thuật)")
            
            # 3. Create Machine Types
            print("\n🏭 Creating machine types...")
            machine_type_cnc = models.MachineType(
                code="CNC",
                name="Máy CNC",
                description="Máy gia công CNC",
                maintenance_cycle="Hàng tháng",
                general_content="Kiểm tra hệ thống điều khiển, động cơ, và độ chính xác",
                department_id=dept_sx_a.id
            )
            
            machine_type_press = models.MachineType(
                code="PRESS",
                name="Máy ép",
                description="Máy ép thủy lực",
                maintenance_cycle="Hàng tuần",
                general_content="Kiểm tra hệ thống thủy lực và an toàn",
                department_id=dept_sx_b.id
            )
            
            machine_type_weld = models.MachineType(
                code="WELD",
                name="Máy hàn",
                description="Máy hàn công nghiệp",
                maintenance_cycle="Hàng tuần",
                general_content="Kiểm tra hệ thống điện và an toàn",
                department_id=dept_kt.id
            )
            
            db.session.add_all([machine_type_cnc, machine_type_press, machine_type_weld])
            db.session.commit()
            print(f"  ✓ Created {models.MachineType.query.count()} machine types")
            
            # 4. Create Equipment
            print("\n⚙️ Creating equipment...")
            equipment_list = [
                models.Equipment(
                    code="CNC-001",
                    name="Máy CNC FANUC Alpha-i",
                    description="Máy CNC 3 trục",
                    location="Xưởng A - Khu vực 1",
                    maintenance_cycle="Hàng tháng",
                    machine_type_id=machine_type_cnc.id,
                    department_id=dept_sx_a.id
                ),
                models.Equipment(
                    code="PRESS-001",
                    name="Máy ép thủy lực 100T",
                    description="Máy ép thủy lực 100 tấn",
                    location="Xưởng B - Khu vực 2",
                    maintenance_cycle="Hàng tuần",
                    machine_type_id=machine_type_press.id,
                    department_id=dept_sx_b.id
                ),
                models.Equipment(
                    code="WELD-001",
                    name="Máy hàn MIG/MAG",
                    description="Máy hàn MIG/MAG 500A",
                    location="Phòng Kỹ Thuật - Khu vực 3",
                    maintenance_cycle="Hàng tuần",
                    machine_type_id=machine_type_weld.id,
                    department_id=dept_kt.id
                ),
            ]
            
            db.session.add_all(equipment_list)
            db.session.commit()
            print(f"  ✓ Created {models.Equipment.query.count()} equipment items")
            
            # 5. Create Global Inspection Criteria
            print("\n📋 Creating global inspection criteria...")
            global_criteria = [
                models.InspectionCriteria(
                    name="Kiểm tra an toàn điện",
                    evaluation_standard="Không có dây điện hở, không có mùi cháy",
                    evaluation_method="Quan sát trực tiếp, kiểm tra mùi",
                    is_global=True,
                    order=1
                ),
                models.InspectionCriteria(
                    name="Kiểm tra bôi trơn",
                    evaluation_standard="Dầu mỡ đầy đủ, không bẩn, không cạn",
                    evaluation_method="Quan sát mực dầu, kiểm tra độ bẩn",
                    is_global=True,
                    order=2
                ),
                models.InspectionCriteria(
                    name="Kiểm tra tiếng ồn bất thường",
                    evaluation_standard="Không có tiếng kêu lạ, rung động bất thường",
                    evaluation_method="Lắng nghe khi vận hành",
                    is_global=True,
                    order=3
                ),
                models.InspectionCriteria(
                    name="Kiểm tra hệ thống làm mát",
                    evaluation_standard="Quạt hoạt động bình thường, nhiệt độ trong giới hạn",
                    evaluation_method="Quan sát quạt, đo nhiệt độ",
                    is_global=True,
                    order=4
                ),
            ]
            
            db.session.add_all(global_criteria)
            db.session.commit()
            print(f"  ✓ Created {len(global_criteria)} global criteria")
            
            # 6. Create Machine Type Specific Criteria
            print("\n📝 Creating machine-type specific criteria...")
            
            # CNC specific criteria
            cnc_criteria = [
                models.InspectionCriteria(
                    name="Kiểm tra độ chính xác trục",
                    evaluation_standard="Sai số < 0.01mm",
                    evaluation_method="Sử dụng đồng hồ so",
                    is_global=False,
                    order=10
                ),
                models.InspectionCriteria(
                    name="Kiểm tra hệ thống dao",
                    evaluation_standard="Dao sắc bén, không bị mẻ",
                    evaluation_method="Quan sát trực tiếp",
                    is_global=False,
                    order=11
                ),
            ]
            
            # Press specific criteria
            press_criteria = [
                models.InspectionCriteria(
                    name="Kiểm tra áp suất thủy lực",
                    evaluation_standard="Áp suất trong khoảng 80-100 bar",
                    evaluation_method="Đọc đồng hồ áp suất",
                    is_global=False,
                    order=20
                ),
                models.InspectionCriteria(
                    name="Kiểm tra hệ thống an toàn",
                    evaluation_standard="Nút khẩn cấp hoạt động tốt",
                    evaluation_method="Test nút khẩn cấp",
                    is_global=False,
                    order=21
                ),
            ]
            
            # Weld specific criteria
            weld_criteria = [
                models.InspectionCriteria(
                    name="Kiểm tra dòng hàn",
                    evaluation_standard="Dòng hàn ổn định, không giật",
                    evaluation_method="Quan sát khi hàn thử",
                    is_global=False,
                    order=30
                ),
                models.InspectionCriteria(
                    name="Kiểm tra khí bảo vệ",
                    evaluation_standard="Áp suất khí đủ, không rò rỉ",
                    evaluation_method="Kiểm tra đồng hồ áp suất",
                    is_global=False,
                    order=31
                ),
            ]
            
            db.session.add_all(cnc_criteria + press_criteria + weld_criteria)
            db.session.flush()
            
            # Link criteria to machine types
            machine_type_cnc.criteria.extend(cnc_criteria)
            machine_type_press.criteria.extend(press_criteria)
            machine_type_weld.criteria.extend(weld_criteria)
            
            db.session.commit()
            print(f"  ✓ Created machine-type specific criteria")
            print(f"    - CNC: {len(cnc_criteria)} criteria")
            print(f"    - Press: {len(press_criteria)} criteria")
            print(f"    - Weld: {len(weld_criteria)} criteria")
            
            print("\n✅ Sample data initialization completed successfully!")
            print("\n📊 Summary:")
            print(f"  - Departments: {models.Department.query.count()}")
            print(f"  - Users: {models.User.query.count()}")
            print(f"  - Machine Types: {models.MachineType.query.count()}")
            print(f"  - Equipment: {models.Equipment.query.count()}")
            print(f"  - Inspection Criteria: {models.InspectionCriteria.query.count()}")
            
            print("\n🔑 Login credentials:")
            print("  Admin: admin / admin123")
            print("  User (Xưởng A): user_sx_a / 123456")
            print("  User (Xưởng B): user_sx_b / 123456")
            print("  User (Kỹ Thuật): user_kt / 123456")
            
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error initializing data: {e}")
            import traceback
            traceback.print_exc()
            sys.exit(1)

if __name__ == "__main__":
    print("🚀 Starting sample data initialization...")
    init_sample_data()
    print("🎉 Done!")
