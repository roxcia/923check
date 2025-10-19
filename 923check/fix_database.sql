-- 修复数据库表结构，将raw_json字段改为LONGTEXT类型
USE xray_security;

-- 修改detection_results表的raw_json字段
ALTER TABLE detection_results MODIFY COLUMN raw_json LONGTEXT;

-- 验证修改结果
DESCRIBE detection_results;
