
USE HomeServices;

-- Sample users
INSERT INTO users (first_name, last_name, email, phone, password)
VALUES
('Joe', 'Smith', 'joe@example.com', '555-1111', 'sample'),
('Jane', 'Johnson', 'jane@example.com', '555-2222', 'sample'),
('Mike', 'Williams', 'mike@example.com', '555-3333', 'sample'),
('Alex', 'Brown', 'alex@example.com', '555-4444', 'sample');

-- Sample service providers
INSERT INTO service_provider
(user_id, business_name, Bio, service_area)
VALUES
(1, 'Joe Home Services', 'General home repair services', 'McAllen'),
(2, 'Jane Cleaning Services', 'Residential cleaning services', 'Edinburg'),
(3, 'Mike Plumbing', 'Home plumbing and repair services', 'Mission'),
(4, 'Alex Electrical Services', 'Electrical repairs and maintenance', 'McAllen');

-- Sample services
INSERT INTO service
(provider_id, service_name, description, price)
VALUES
(1, 'General Home Repair', 'Basic home repair services', 75.00),
(2, 'Cleaning', 'Residential house cleaning', 100.00),
(3, 'Plumbing', 'Basic plumbing repair services', 125.00),
(4, 'Electrical', 'Electrical repairs and maintenance', 150.00);
