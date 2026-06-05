#!"C:\Users\acer\AppData\Local\Programs\Python\Python311\python.exe"
print("content-type:text/html \r\n\r\n")
import pymysql, cgi, cgitb
from datetime import datetime
cgitb.enable()
store = cgi.FieldStorage()
con = pymysql.connect(host="localhost", password="", user="root", database="quickfix")
cur = con.cursor()
userid = store.getvalue("id")



print("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>user active requests</title>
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
            color: #ffffff;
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
        box-shadow: 0 0 5px rgba(18, 18, 18, 0.9);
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
    .control2{
            width:350px !important;
    }
    .control2:focus {
        outline: none; 
        box-shadow: 0 0 5px rgba(18, 18, 18, 0.9);
    }
    .form-select:focus {
        outline: none; 
        border-color: #14000A !important; 
        box-shadow: 0 0 5px rgba(18, 18, 18, 0.9);

    }
     table.super-table {
         border-collapse: collapse !important;
        margin: 0 auto; /* Centers the table */
        width: 80%; /* Adjust table width */
        
    }
    .mech:hover {
            background-color: #020202;
            box-shadow: 0 6px 8px rgba(54, 54, 54, 0.71);
        }
    }
     .text2{
              color: #083D77 !important;
            transition: all ease 0.6s;
            }  

    .super-table th, .super-table td {
        border: 1px solid #020202 !important; 
        text-align: center; /* Centers text in cells */
    }

    .super-table th {
        background-color: #f5c6cb; /* Adds background color for header */
    }

    .btn-custom {
        width: auto; /* Adjusts width according to content */
        background-color: #28a745; /* Button color */
        color: white; /* Text color */
    }
    #impo{
color:#083D77 !important;
}

.completed{
background-color:rgba(28, 197, 200, 0.838) important;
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
                    <a class="nav-link " href="./userDashboard.py?id={userid}">
                       Home
                    </a>
                </div>
                <div class="accordion-item ">
                     <a class="nav-link " href="./help.py?id={userid}">
                       Help ?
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
                            <a href="./userPendingrequests.py?id={userid}" class="text-decoration-none text">Pending Requests</a>
                            <a href="./userActiverequests.py?id={userid}" class="text-decoration-none  text" id="impo">Active Requests</a>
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
                            <a href="./userCompletedrequests.py?id={userid}" class="text-decoration-none text">Completed requests</a>
                            <a href="./userCancelledrequests.py?id={userid}" class="text-decoration-none text">Cancelled requests</a>
                        </div>
                    </div>
                </div>
            </div>
        </div>""")

mech = f"""select * from problem where userstatus='stucked' and mechstatus='accepted' and finalstatus=''"""
cur.execute(mech)
mechdetails = cur.fetchall()

if mechdetails:
    pid=mechdetails[0][0]
    userid = mechdetails[0][1]
    mechid = mechdetails[0][2]
    problem = mechdetails[0][4]
    area = mechdetails[0][6]
    mechname = mechdetails[0][8]
    status = mechdetails[0][3]
    mechstatus = mechdetails[0][9]
    reqtime=mechdetails[0][17]
    reqtime2=reqtime[0:16]
    acctime=mechdetails[0][18]
    acctime2 = reqtime[0:16]
    enable=mechdetails[0][25]
    vehiclemodel=mechdetails[0][26]

    user=f"""select * from mechreg where id='{mechid}'"""
    cur.execute(user)
    userdetails=cur.fetchall()
    print(f"""
        <div class="col-md-9 col-lg-10 main-content ms-1 rounded-2">
            <table class="table table-striped table-dark table-bordered" style=" font-size:17px !important;">
        <thead>
            <tr class="table-secondary">
                <th scope="col">Your problem</th>
                <th scope="col">Vehicle model</th>
                <th scope="col">Stucked city</th>
                <th scope="col">Requested time</th>
                <th scope="col">Accepted time</th>
                <th scope="col">Mechanic name</th>
                <th scope="col">Profile Picture</th>
                <th scope="col">Phone Number</th>
                <th scope="col">Mechanic status</th>
                <th scope="col">Action</th>
                </tr>
        </thead>
        <tbody>
            <tr>
                <td scope="row">{problem}</td>
                <td>{vehiclemodel}</td>
                <td>{area}</td>
                <td>{reqtime2}</td>
                <td>{acctime2}</td>
                <td>{mechname}</td>
                <td><img src="assets/{userdetails[0][23]}" width="80px"></td>
                <td>{userdetails[0][5]}</td>
                <td><span class="badge text-bg-success">{mechstatus}</span></td>
                <form method="post">
                <td><button type="button" class="btn btn-warning mb-3" data-bs-toggle="modal" data-bs-target="#exampleModal2">Re-assign</button>
                <input type="submit" class="btn btn-secondary   {'' if enable else 'disabled'}" style="background-color: rgba(28, 197, 200, 0.838) !important; " name="completed" value="Completed ?"> </td> </form>
            </tr>
        </tbody>
    </table>
        </div>
    </div>
    """)

    print(f"""
        <div class="modal fade" id="exampleModal2" tabindex="-1" aria-labelledby="exampleModalLabel2" aria-hidden="true">
          <div class="modal-dialog modal-lg">
            <div class="modal-content">
              <div class="modal-header">
                <h1 class="modal-title fs-5" id="exampleModalLabel2">Re-assign to another mechanic</h1>
                <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
              </div>
              <div class="modal-body">
                <form id="reassignForm" method="post">""")

    mechtable = "SELECT * FROM mechreg WHERE status='' "
    cur.execute(mechtable)
    table = cur.fetchall()

    normal = """select * from problem where userstatus='stucked' and mechstatus='accepted' and finalstatus=''"""
    cur.execute(normal)
    normal_table = cur.fetchall()

    if normal_table:
        if table:
            print("""
                     <table class="w-100 table table-striped table-dark table-bordered" style="font-size:16px; width:770px !important;">
                        <thead>
                            <tr class="table-secondary text-center">
                                <th scope="col">Mechanic name</th>
                                <th scope="col">Profile picture</th>
                                <th scope="col">City</th>
                                <th scope="col">Area</th>
                                <th scope="col">Status</th>
                                <th scope="col">Action</th>
                            </tr>
                        </thead>
                        <tbody>""")

        for i in table:
            mid = i[0]
            name = i[1]
            city = i[10]
            area = i[8]
            pic = i[23]

            print(f"""
                            <tr>
                                <td>{name}</td>
                                <td><img src="./assets/{pic}" width="80px"></td>
                                <td>{city}</td>
                                <td>{area}</td>
                                <td><span class="badge text-bg-success">Available</span></td>
                                <td><form method="post">
                                    <input type="submit" class="btn btn-success" value="Request" name="request">

                                </td>
                            </tr>""")

        print("""
                        </tbody>
                     </table>
                  </div>
                  <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
                    </form>
                  </div>
                </div>
              </div>
            </div>
            """)

    request = store.getvalue("request")
    if request != None:
        assign = f"""update mechreg set status='' where id='{mechid}'"""
        cur.execute(assign)
        con.commit()
        problem = f"""update problem set mechname='{name}', mechanicid='{mid}', reassign='Re-assigned' where userid='{userid}' and finalstatus='' and requestedtime='{reqtime}'"""
        cur.execute(problem)
        con.commit()
        assign = f"""update mechreg set status='booked' where id='{mid}'"""
        cur.execute(assign)
        con.commit()
        print(f"""<script>location.href="userActiverequests.py?id={userid}"
                                        alert("Request was sent to mechanic {name}!")</script>""")

    completed=store.getvalue("completed")
    if completed != None:
        current_time = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
        status=f"""update problem set finalstatus='solved', userstatus='', finishedtime='{current_time}' where userid='{userid}' and userstatus='stucked' and mechstatus='accepted' """
        cur.execute(status)
        con.commit()
        updateuser = f"""update userreg set status=''"""
        cur.execute(updateuser)
        con.commit()
        updatemech = f"""update mechreg set status=''"""
        cur.execute(updatemech)
        con.commit()
        print(f"""<script>location.href="userFeedback.py?id={userid}&pid={pid}"
                                    alert("Please give feedback for the mechanic!")
                              </script>""")

else:
    print("""
    <h2 class="ms-5 mt-3">No requests found as now..</h2>
    </body>
</html>
""")


