# SkillBridge-LMS-Engine---Python
An enterprise training and certification platform for an organisation whose learner numbers had outgrown its disconnected systems.


SkillBridge LMS — Enterprise Python Engine Python · concurrency · design patterns | Five-part build, designed and coded solo
University project
An enterprise training and certification platform for an organisation whose learner numbers had outgrown its disconnected
systems. I modelled the domain, built a thread-safe registration engine, added a monitoring subsystem, measured and
improved its performance, designed the learner and admin interfaces, and finished with an automated test suite and a microser-
vices readiness assessment. The engine, tests and measurements are runnable code with recorded output; the interface
screens are design prototypes.
WHAT I BUILT
• Domain model and patterns: Learner, Course, Registration,
Assessment and SupportTicket, with Singleton (configuration),
Factory (academic, registration and technical tickets) and Strat-
egy (assessment result calculation).
• Registration engine: validation, duplicate and capacity rules
run concurrently with ThreadPoolExecutor. A per-course Lock
fixes the check-then-act race that otherwise lets a course exceed
capacity; a demo script proves the bug first.
• Bugzot monitoring: a custom monitoring subsystem with wall-
clock timing and structured logging around the engine.
• Performance: found logging was the bottleneck and moved
routine successes off the live console path (still logged to file):
42 000 to 65 000 tx/s on 5 000 registrations in the report run
(1.3 to 1.55× across runs). cProfile shows 610 155 to 470 158
function calls (23% fewer).
• Quality: 46 automated unit tests, including 50 simultaneous
requests for a course with 5 seats.
• Design: learner and admin UI designs and a microservices
proposal.


BUILT WITH
Python threading ThreadPoolExecutor Locks Singleton
Factory Strategy logging cProfile unittest
Microservices design


<img width="498" height="226" alt="image" src="https://github.com/user-attachments/assets/e39612bb-08b0-4317-9646-9eb2e9f619c4" />
<img width="724" height="302" alt="image" src="https://github.com/user-attachments/assets/74993981-72e2-4ab4-a0c9-84804ab72db5" />
