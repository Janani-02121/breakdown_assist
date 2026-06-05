#!"C:\Users\acer\AppData\Local\Programs\Python\Python311\python.exe"
print("content-type:text/html \r\n\r\n")
import pymysql, cgi, cgitb,random,smtplib
cgitb.enable()
store = cgi.FieldStorage()
con = pymysql.connect(host="localhost", password="", user="root", database="quickfix")
cur = con.cursor()

req="""select * from mechreg where requeststatus=''"""
cur.execute(req)
requests=cur.fetchall()

maxid=f"""select max(id) from mechreg"""
cur.execute(maxid)
mechid=cur.fetchone()
if mechid[0]!=None:
    if mechid[0]<10:
        mechnum="MECH000"+str(mechid[0])
    elif mechid[0]<100:
        mechnum = "MECH00" + str(mechid[0])
    elif mechid[0]<1000:
        mechnum = "MECH0" + str(mechid[0])
else:
    mechnum="MECH0001"



print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>New mechanic requests</title>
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
            font-weight: 500;
            border-radius: 10px;
        }

        .nav-link:hover {
            background-color: #083D77;
            color: #ffffff !important;
        }

        .nav-link:active {
            background-color: #083D77 !important;
            color: #ffffff !important;
        }

        .active {
            background-color: #083D77 !important;
            color: #ffffff;
            border-radius: 4px;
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
            border-radius: 5px;
            font-size: 17px;
            box-shadow: 0 4px 6px rgba(244, 67, 54, 0.71);
            transition: all ease 0.6s;
        }
        .nav-link{
            background-color: #FFF8F0;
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

    </style>
</head>

<body>
    <div class="main-header">
        <a href="#"><img src="./assets/logo.png" width="350px"></a>
        <h1> New Mechanic Requests</h1>
        <a class="logout-btn text-decoration-none" href="./adminLogin.py" >Logout</a>
    </div>

    <div class="container-fluid mt-3 flex-grow-1 d-flex">
        <div class="col-md-3 col-lg-2 d-flex flex-column rounded-2 p-3" id="sidebar">
            <div class="accordion" id="accordionExample">
                <div class="accordion-item">
                    <a class="nav-link " href="./adminDashboard.py">
                       Dashboard
                    </a>
                </div>
                <div class="accordion-item ">
                    <h2 class="accordion-header">
                        <button class="accordion-button active collapsed" style="color: #FFF8F0;"  type="button" data-bs-toggle="collapse" data-bs-target="#collapseTwo" aria-expanded="false" aria-controls="collapseTwo">
                            Registration requests
                        </button>
                    </h2>
                    <div id="collapseTwo" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./adminMechRequests.py" style="color: #083D77;" class="text-decoration-none text">Mechanic Requests</a>
                        </div>
                    </div>
                </div>
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapseThree" aria-expanded="false" aria-controls="collapseThree">
                            Current Problems
                        </button>
                    </h2>
                    <div id="collapseThree" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./adminpending.py" class="text-decoration-none text">Pending Requests</a>
                            <a href="./adminactive.py" class="text-decoration-none text">Active Requests</a>
                        </div>
                    </div>
                </div>
              <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed "  type="button" data-bs-toggle="collapse" data-bs-target="#collapseFour" aria-expanded="false" aria-controls="collapseFour">
                            Completed Problems
                        </button>
                    </h2>
                    <div id="collapseFour" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./admincompleted.py" class="text-decoration-none text">Completed Requests</a>
                            <a href="./admincncelled.py" class="text-decoration-none text">Cancelled Requests</a>
                        </div>
                    </div>
                </div>
                <div class="accordion-item ">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed "  type="button" data-bs-toggle="collapse" data-bs-target="#collapseFive" aria-expanded="false" aria-controls="collapseFive">
                            Revenue
                        </button>
                    </h2>
                    <div id="collapseFive" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./priceUpdate.py" class="text-decoration-none text">Price Settings</a>
                            <a href="./adminRevenue.py"  class="text-decoration-none text">Admin revenue</a>
                        </div>
                    </div>
                </div>
                 <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed"  type="button" data-bs-toggle="collapse" data-bs-target="#collapsesix" aria-expanded="false" aria-controls="collapsesix">
                        Profile
                        </button>
                    </h2>
                    <div id="collapsesix" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./userProfile.py" class="text-decoration-none text">User Profile</a>
                            <a href="./mechanicProfile.py"  class="text-decoration-none text">Mechanic Profile</a>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div class="col-md-9 col-lg-10 main-content ms-1 rounded-2"> """)

if requests:
    for i in requests:
        print(f"""
    <table class="table table-striped table-dark table-bordered ">
        <thead>
            <tr class="table-secondary">
                <th scope="col">Name</th>
                <th scope="col">DOB</th>
                <th scope="col">Experience</th>
                <th scope="col">Expert in</th>
                <th scope="col">Action</th>
                </tr>
        </thead>
        <tbody>
            <tr>
                <th scope="row">{i[1]+" "+i[2]}</th>
                <td>{i[3]}</td>
                <td>{i[15]} years</td>
                <td>{i[13]}</td>
                <td>
                    <button type="button" class="btn btn-secondary" data-bs-toggle="modal" data-bs-target="#staticBackdrop1{i[0]}">
                       View details
                    </button>
                </td>
            </tr>
        </tbody>
    </table>

    <div class="modal fade" id="staticBackdrop1{i[0]}" data-bs-backdrop="static" data-bs-keyboard="false" tabindex="-1" aria-labelledby="staticBackdropLabel" aria-hidden="true">
        <div class="modal-dialog">
            <div class="modal-content">
                <div class="modal-header">
                    <h1 class="modal-title fs-5" id="staticBackdropLabel"><h3>Mechanic details</h3></h1>
                    <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                </div>
                <div class="modal-body ">
                    <h4 class="fw-bold d-inline">Name : </h4><span>{i[1]+" "+i[2]} </span> <br>
                    <h4 class="fw-bold d-inline">DOB : </h4><span> {i[3]} </span> <br>
                    <h4 class="fw-bold d-inline">Phone : </h4><span> {i[5]} </span> <br>
                    <h4 class="fw-bold d-inline">Email : </h4><span> {i[6]} </span> <br>
                    <h4 class="fw-bold d-inline">Address1 : </h4><span> {i[7]} </span> <br>
                    <h4 class="fw-bold d-inline">Address2 : </h4><span> {i[8]} </span> <br>
                    <h4 class="fw-bold d-inline">Zipcode : </h4><span> {i[9]} </span> <br>
                    <h4 class="fw-bold d-inline">City : </h4><span> {i[10]} </span> <br>
                    <h4 class="fw-bold d-inline">State : </h4><span> {i[11]} </span> <br>
                    <h4 class="fw-bold d-inline">Country : </h4><span> {i[12]} </span> <br>
                    <h4 class="fw-bold d-inline">Expert : </h4><span> {i[13]} </span> <br>
                    <h4 class="fw-bold d-inline">License : </h4><span><img src="./Assets/{i[14]}" width="100px"> </span> <br>
                    <h4 class="fw-bold d-inline">Experience (In years) : </h4><span> {i[15]} </span> <br>
                    <h4 class="fw-bold d-inline">Other services : </h4><span> {i[16]} </span> <br>
                    <h4 class="fw-bold d-inline">Business name : </h4><span> {i[17]} </span> <br>
                    <h4 class="fw-bold d-inline">Tax ID : </h4><span> {i[18]} </span> <br>
                </div>
                <div class="modal-footer">
                <form method="post">
                    <input type="submit" class="btn btn-success" name="approve" value="Approve">
                    <input type="submit" class="btn btn-danger" name="reject" value="Reject">
                    <input type="hidden" value="{i[6]}" name="email">
                    <input type="hidden" value="{i[0]}" name="id">
                    <input type="hidden" value="{i[17]}" name="bname">
                    <input type="hidden" value="{i[1]}+" "+{i[2]}" name="name">
                    </form>
</div>
</div>
</div>
</div>
</div>
</div>""")
else:
    print(""" <h2> No requests found as of now..</h2>
</body>
</html>""")








approve=store.getvalue("approve")

if approve!=None:
    mechanic_ID=store.getvalue("id")
    email=store.getvalue("email")
    name=store.getvalue("name")
    businessname=store.getvalue("bname")
    r = random.randint(1000, 9999)
    slymail = email[0:4]
    password = slymail + str(r)
    fromadd = 'jananiasha08@gmail.com'
    password2 = 'ubgz fccw loih epib'
    toadd = email
    subject = """Mechanic registration process"""
    body = f"Congratulations {name}. You are successfully registered with  QUICK FIX.\n This is your Login ID: {mechnum} and password: {password}"
    msg = f"""Subject: {subject}\n\n{body}"""
    server = smtplib.SMTP('smtp.gmail.com:587')
    server.ehlo()
    server.starttls()
    server.login(fromadd, password2)
    server.sendmail(fromadd, toadd, msg)
    server.quit()
    status=f"""update mechreg set requeststatus='approved', userID='{mechnum}', password='{password}' where id='{mechanic_ID}'"""
    cur.execute(status)
    mechstatus=con.commit()
    print(f"""<script>location.href="adminMechRequests.py"
                    alert("'{businessname}' has been successfully registered!")
              </script>""")


reject=store.getvalue("reject")
if reject !=None:
    mechanic_ID=store.getvalue("id")
    businessname=store.getvalue("bname")
    name=store.getvalue("name")
    email=store.getvalue("email")
    fromadd = 'jananiasha08@gmail.com'
    password2 = 'ubgz fccw loih epib'
    toadd = email
    subject = """Company registration process"""
    body = f"Hello, {name}!. Your company does not met with our qualifications. So it has been declined. "
    msg = f"""Subject: {subject}\n\n{body}"""
    server = smtplib.SMTP('smtp.gmail.com:587')
    server.ehlo()
    server.starttls()
    server.login(fromadd, password2)
    server.sendmail(fromadd, toadd, msg)
    server.quit()
    status = f"""update  mechreg set requeststatus='rejected' where id='{mechanic_ID}'"""
    cur.execute(status)
    mechstatus = con.commit()
    print(f"""<script>alert("'{businessname}' has been rejected!")
                            location.href="./adminMechRequests.py"</script>""")

