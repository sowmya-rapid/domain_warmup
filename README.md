# Domain Warmup Service

Minimal MVP for email domain warm-up.

Warm-up execution flow (in words)

1.Server starts
2.Scheduler thread starts
3.Scheduler triggers job
4.Planner decides count
5.Engine loops emails
6.SMTP mock prints
7.Job completes