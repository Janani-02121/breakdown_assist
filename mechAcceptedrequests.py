#!"C:\Users\acer\AppData\Local\Programs\Python\Python311\python.exe"
print("content-type:text/html \r\n\r\n")
import pymysql, cgi, cgitb, smtplib

cgitb.enable()
store = cgi.FieldStorage()
con = pymysql.connect(host="localhost", password="", user="root", database="quickfix")
cur = con.cursor()
mechid = store.getvalue("id")

mechdetails = f"""select * from mechreg where id='{mechid}'"""
cur.execute(mechdetails)
mech = cur.fetchall()
print("""

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mechanic accepted requests</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH" crossorigin="anonymous">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz" crossorigin="anonymous"></script>
    <script src="https://unpkg.com/boxicons@2.1.4/dist/boxicons.js"></script>
        <link href='https://unpkg.com/boxicons@2.1.4/css/boxicons.min.css' rel='stylesheet'>

    <style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,100;0,200;0,300;0,400;0,500;0,600;0,700;0,800;0,900;1,100;1,200;1,300;1,400;1,500;1,600;1,700;1,800;1,900&display=swap');
    *{
        margin: 0px;
        padding: 0px;
        box-sizing: border-box;
        font-family: "Poppins", sans-serif;
        font-weight: 300;
    }
        body {
            background-color: #FFF8F0;
            color: #020202;
            display: flex;
            flex-direction: column;
            align-items: center;
            font-size: 22px;
            height: 100vh;
        }

        form {
            width: 500px;
        }

        .side-nav1 {
            font-size: 20px;
            font-weight: 500;
        }

        .custom-shadow {
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
        }

        .blur-effect {
            backdrop-filter: blur(1px); 
            background-color: rgba(255, 255, 255, 0.2); 
            padding: 20px;
            border-radius: 10px;
        }

        #sidebar {
            background: rgba(255, 255, 255, 0.1); 
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
        }

        .main-content {
            flex-grow: 1;
            padding: 20px;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2); 
            background: rgba(255, 255, 255, 0.01); 
        }

        .nav-link {
            padding: 10px 20px;
            color: #000;
            text-decoration: none;
            display: block;
            font-size: 17px; /* Make all text the same size */
            transition: all ease 0.6s;
            font-weight: 500;
            background-color: #FFF8F0;
            border-radius: 10px;

        }

        .nav-link:hover {
            background-color: #083D77;
            color: #ffffff !important;
            border-radius: 10px;
        }

        .nav-link:active {
            background-color: #083D77 !important;
            color: #ffffff !important;
        }

        .active {
            background-color: #083D77 !important;
            color: #ffffff !important;
            border-radius: 10px;
        }

        .text {
            font-size: 17px;
            color: #000000;
            padding: 5px 10px;
            transition: all ease 0.6s;
        }
        .text:hover{
            color: #083D77;
            transition: all ease 0.6s;

        }
          #impo{
            color:#083D77 !important;
            }

        .accordion-item {
            margin-bottom: 20px; 
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(128, 125, 125, 0.527); 
        }

        .accordion-button {
            font-size: 17px;
            font-weight: 500;
            padding: 10px 20px;
            border-radius: 10px;
            transition: all ease 0.6s;
            background-color: #FFF8F0;

        }
        .helo:hover{
            background-color: #6C5F4B !important;
            color: #FFF8F0;
            transition: all ease 0.6s;

        }
        .accordion-button:hover{
            background-color: #083D77;
            color: #FFF8F0;
            transition: all ease 0.6s;

        }

        .accordion-body{
            background-color: #FFF8F0;
                    }

        .accordion-body a{
            color: #ff8800;
                    }
        .accordion-item a {
            display: block;
            padding: 10px 20px;
            font-size: 17px;
            font-weight: 500;
        }

        .main-header {
            position: relative;
            width: 100%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 20px;
            height: 100px;
        }

        .main-header h1 {
            margin-left: -150px;
            text-align: center;
            flex-grow: 1;
        }

        .logout-btn {
            background-color: rgb(244, 67, 54);
            color: #fff;
            border: none;
            padding: 10px 20px;
            border-radius: 10px;
            font-size: 17px;
            box-shadow: 0 4px 6px rgba(244, 67, 54, 0.71); 
            transition: all ease 0.6s;
        }

        .logout-btn:hover {
            background-color: #d32f2f;
            box-shadow: 0 6px 8px rgba(255, 112, 101, 0.71);
        }

        .main-header img {
            max-width: 350px;
        }
        .lol{
            color: #ffffff !important;
        }
        .accordion-button{
            box-shadow: none !important;
        }
        .form-control{
        width:200px !important;
        }
.form-control:focus {
        outline: none; 
        border-color: #28a745; 
        box-shadow: 0 0 5px rgba(40, 167, 69, 0.5);
    }
    </style>
</head>""")



print(f"""
<body>
    <div class="main-header">
        <a href="#"><img src="./assets/logo.png" width="350px"></a>
        <h1>Active Requests</h1>
        <a class="logout-btn text-decoration-none" href="./userLogin.py" >Logout</a>
    </div>

    <div class="container-fluid mt-3 flex-grow-1 d-flex">
        <div class="col-md-3 col-lg-2 d-flex flex-column rounded-2 p-3" id="sidebar">
            <div class="accordion" id="accordionExample">
                <div class="accordion-item">   
                    <a class="nav-link " href="./mechanicDashboard.py?id={mechid}">
                       Home
                    </a>
                </div>

                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed active" type="button" data-bs-toggle="collapse" data-bs-target="#collapseThree" aria-expanded="false" aria-controls="collapseThree">
                            Current Requests
                        </button>
                    </h2>
                    <div id="collapseThree" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./mechNewrequests.py?id={mechid}"  class="text-decoration-none text">Pending Requests</a>
                            <a href="./mechAcceptedrequests.py?id={mechid}" id="impo" class="text-decoration-none text">Active Requests</a>
                        </div>
                    </div>
                </div>
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFour" aria-expanded="false" aria-controls="collapseFour">
                        Completed Requests
                        </button>
                    </h2>
                    <div id="collapseFour" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./mechCompletedrequests.py?id={mechid}" class="text-decoration-none text">Completed requests</a>
                            <a href="./mechCancelledrequests.py?id={mechid}" class="text-decoration-none text">Cancelled requests</a>
                        </div>
                    </div>
                </div>
                <div class="accordion-item">
                     <a class="nav-link " href="./mechFeedback.py?id={mechid}">
                     My Ratings
                    </a>
                </div>
            </div>
        </div>""")

mech=f"""select * from problem where userstatus='stucked' and mechstatus='accepted' and mechspl='' and mechanicid='{mechid}' """
cur.execute(mech)
mechdetails=cur.fetchall()

if mechdetails:
    userid = mechdetails[0][1]
    problem = mechdetails[0][4]
    area = mechdetails[0][6]
    mechname = mechdetails[0][8]
    status = mechdetails[0][3]
    mechstatus = mechdetails[0][9]
    requestsedtime=mechdetails[0][17]
    vehiclemodel=mechdetails[0][26]

    userdetails = f"""select * from userreg where id='{userid}' """
    cur.execute(userdetails)
    userdetails = cur.fetchall()

    print(f"""
        <div class="col-md-9 col-lg-10 main-content ms-1 rounded-2">
            <table class="table table-striped table-dark table-bordered "  style=" font-size:17px !important;">
        <thead>
            <tr class="table-secondary">
                <th scope="col">Driver name</th>
                <th scope="col">Profile picture </th>
                <th scope="col">Phone number</th>
                <th scope="col">Problem</th>
                <th scope="col">Vehicle model</th>
                <th scope="col">Stucked city</th>
                <th scope="col">Stucked area</th>
                <th scope="col">Action</th>
                </tr>
        </thead>
        <tbody>
            <tr>
                <td scope="row">{userdetails[0][1]}</td>
                <td><img src="Assets/{userdetails[0][19]}" width="80px"></td>
                <td>{userdetails[0][5]}</td>
                <td>{problem}</td>
                <td>{vehiclemodel}</td>
                <td>{userdetails[0][5]}</td>
                   <td>{area}</td>
            <form method="post">    <td> <input type="submit" class="btn btn-warning" value="Done " name="accept" > 
                </td></form>
            </tr>
        </tbody>
    </table>
        </div>
    </div>
    """)
    accept=store.getvalue("accept")
    if accept != None:
        status=f"""update problem set mechspl='enable' where mechanicid='{mechid}' and requestedtime='{requestsedtime}'"""
        cur.execute(status)
        con.commit()
        print(f"""<script>location.href="mechAcceptedrequests.py?id={mechid}"
                                    alert("Payment will receive soon!")
                              </script>""")

else:
        print("""
    <h2 class="ms-5 mt-3">No requests found as now..</h2>
    </body>
</html>
""")


