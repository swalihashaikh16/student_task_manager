import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "3vub3pNGbd7nJBB.root",
        password = "VE27kMhfw4dAElK0",
        database = "student_task_manager",
        port = 4000
    )

    return connection