# OpsFlo – Assumptions, Trade-offs and Future Improvements

## 1. Assumptions

While developing this project, I made a few assumptions to keep the application simple and easy to use.

- The user will enter a maintenance complaint in normal English.
- Each complaint should contain a maximum of 500 characters.
- Every complaint should be classified into Electrical, Mechanical, Sensor, or Unknown.
- Each complaint should be assigned a priority level: High, Medium, or Low.
- All valid complaints should be stored in a database so they can be viewed later.
- SQLite is sufficient for this project because it is lightweight and does not require a separate database server.

## 2. Trade-offs

During development, I chose keyword-based classification because it was simple to implement and easy to test. It also gives quick results. However, it cannot understand the complete meaning of every sentence, especially when users describe the same problem in different ways.

I selected SQLite because it is easy to configure and works well for a small application. For a larger application with many users and more data, PostgreSQL would be a better option.

I used predefined rules to assign priority levels. This makes the application straightforward, but these rules may not identify every serious maintenance situation correctly.

I used JSON to generate structured reports because it is easy to read and can be used by other applications. However, adding schema validation would make the output more reliable.

I used Python's built-in unittest framework because it does not require installing additional testing packages and helps verify individual functions.

## 3. Challenges and Limitations

While building OpsFlo, I focused on completing the main maintenance complaint-processing workflow. However, the current version has some limitations.

- The application identifies issues using predefined keywords.
- It may not understand complaints that use different words to describe the same problem.
- If a complaint contains matching keywords from multiple categories, the application may classify it as Unknown.
- Priority is assigned using predefined rules and may not always reflect the actual seriousness of a machine problem.
- The application currently runs in the terminal and does not have a web interface.
- An LLM is not yet integrated into the Task 1 classification process.

## 4. Future Improvements

If I continue developing OpsFlo for real-world industrial use, I would like to make the following improvements:

- Integrate an LLM to understand maintenance complaints more naturally instead of depending only on predefined keywords.
- Add JSON schema validation to ensure that generated reports always follow the required format.
- Use PostgreSQL to support larger amounts of data and multiple users.
- Develop REST APIs using FastAPI so other applications can communicate with OpsFlo.
- Add login functionality and different access permissions for users.
- Introduce human review for high-priority and safety-related complaints.
- Improve logging and error monitoring to make debugging easier.
- Add more test cases for database operations and unexpected situations.
- Deploy the application in a secure environment so maintenance teams can access it.

## 5. Conclusion

Building OpsFlo helped me understand how to accept maintenance complaints, process them using Python, generate structured JSON reports, and store the information in a database.

I also gained practical experience in input validation, exception handling, logging, and automated testing.

The current version covers the basic maintenance complaint-processing workflow. With LLM integration and the improvements mentioned above, it can be developed into a more useful and reliable maintenance management application.