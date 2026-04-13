from vanna.integrations.local.agent_memory import DemoAgentMemory

memory = DemoAgentMemory()

memory.save_correct_sql("How many patients?", "SELECT COUNT(*) FROM patients")
memory.save_correct_sql("List all doctors", "SELECT * FROM doctors")
memory.save_correct_sql("Total revenue", "SELECT SUM(total_amount) FROM invoices")

print("Memory seeded successfully")