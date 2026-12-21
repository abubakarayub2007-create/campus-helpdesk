-- Query 1: Which devices currently need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- Query 2: How many devices are in each status category?
SELECT status, COUNT(*) AS total_devices
FROM devices
GROUP BY status
ORDER BY total_devices DESC, status;

-- Query 3: Which active laptops or desktops are assigned to individuals (not a lab)?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Active'
  AND device_type IN ('Laptop', 'Desktop')
ORDER BY device_id;
```[cite: 9]

Ready for **Task 3 (`backup_estimator.py`)** whenever you are[cite: 3, 4].