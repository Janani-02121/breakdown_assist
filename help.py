#!"C:\Users\acer\AppData\Local\Programs\Python\Python311\python.exe"
print("Content-type:text/html \r\n\r\n")
import pymysql, cgi, cgitb, smtplib
from datetime import datetime
cgitb.enable()
store = cgi.FieldStorage()
con = pymysql.connect(host="localhost", password="", user="root", database="quickfix")
cur = con.cursor()
userid = store.getvalue("id")


mech_query = """SELECT * FROM mechreg WHERE requeststatus='approved' AND status=''"""
cur.execute(mech_query)
mechanic = cur.fetchall()
mechaddress = mechanic[0][8] if mechanic else None

print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Help</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH" crossorigin="anonymous">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz" crossorigin="anonymous"></script>
    <script src="https://unpkg.com/boxicons@2.1.4/dist/boxicons.js"></script>
        <link href='https://unpkg.com/boxicons@2.1.4/css/boxicons.min.css' rel='stylesheet'>
      <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.6.0/css/all.min.css" integrity="sha512-Kc323vGBEqzTmouAECnVceyQqyqdsSiqLQISBL29aUW4U/M7pSPA/gEUZQqv1cwx4OnYxTxve5UMg5GT6L4JJg==" crossorigin="anonymous" referrerpolicy="no-referrer" />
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
           overflow-x:hidden;   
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
         .a-item {
            margin-bottom: 20px; 
            border-radius: 10px;
            width:auto !300px;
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
        .upi {
            font-size: 17px;
            font-weight: 500;
            padding: 10px 20px;
            border-radius: 10px;
            transition: all ease 0.6s;
            background-color: #ffffff;
            width:482px !important;
        }
         .upi:hover{
            background-color: #083D77;
            color: #FFF8F0;
            transition: all ease 0.6s;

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
        .a-body{
            background-color: #FFFFFF;
            width:400px !important;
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
    </style>
</head>""")

print(f"""
<body>
    <div class="main-header">
        <a href="#"><img src="./assets/logo.png" width="350px"></a>
        <h1>Help</h1>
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
                     <a class="nav-link active" href="./help.py?id={userid}">
                       Help ?
                    </a>
                </div>
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapseThree" aria-expanded="false" aria-controls="collapseThree">
                            Current Requests
                        </button>
                    </h2>
                    <div id="collapseThree" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./userPendingrequests.py?id={userid}" class="text-decoration-none text">Pending Requests</a>
                            <a href="./userActiverequests.py?id={userid}" class="text-decoration-none text">Active Requests</a>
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


user_query = f"""select * from userreg where id='{userid}' and status='' """
cur.execute(user_query)
details = cur.fetchall()

if details:
    username = details[0][1]
    useraddress = details[0][8]
    price=f"""select * from prizes where id=1"""
    cur.execute(price)
    prize=cur.fetchall()
    tire=prize[0][1]
    heat=prize[0][2]
    brake=prize[0][3]
    battery=prize[0][4]
    electical=prize[0][5]
    fluid=prize[0][6]
    print(f"""
        <div class="col-md-9 col-lg-10 main-content ms-1 rounded-2">
        <div class="container">
        <div class="row">
        <div class="col-md-4">
            <form method="post">
               
                <h2 class="ms-5 mt-4">What happened to your vehicle?</h2>
                <select name="whathappened" class="form-select  w-50 ms-5 mt-3">
                    <option value="">Select here</option>
                    <option value="flattire">Flat Tire  -   &#8377;{tire}</option>
                    <option value="overheating_engine">Overheating Engine  -   &#8377;{heat}</option>
                    <option value="break_failure">Brake Failure  -   &#8377;{brake}</option>
                    <option value="battery_issue">Battery Issues  -   &#8377;{battery}</option>
                    <option value="electrical_issues">Electrical Issues  -   &#8377;{electical}</option>
                    <option value="fluid_leaks">Fluid Leaks  -   &#8377;{fluid}</option>
                </select>
                </div>
        
                <div class="col-md-4 text-center">
                <h4 class="ms-5 or mt-5">(OR)</h4>
                </div>
                
                <div class="col-md-4">
                <h2 class=" mt-4 mb-3 ">Write your problem below</h2>
                <div class="form-floating">
                    <textarea class="form-control control2 w-50 h-50 bg-light" name="comment" placeholder="leave a comment"></textarea>
                    <label for="floatingTextarea" class="ms-5">Comments</label>
                </div>
                </div>
                </div>
                <div class="row mx-auto">
                 <label class="form-label ms-5  mt-5">Enter your vehicle model</label>
                <input type="text" name="vehiclemodel" required class="form-control ms-5 w-25">
                <label class="form-label ms-5  mt-5">Enter your city name</label>
                <input type="text" name="city" required class="form-control ms-5 w-25">
                 <label class="form-label ms-5 mt-4">Enter your current place</label>
                <input type="text" name="currentplace" required class="form-control h-25  ms-5 w-25"></div>
                <div class="row mx-auto">
                <input type="submit" name="search" class="btn mech w-25 float-start btn-dark  ms-5 mt-5" value="Search for mechanic">
            </form>
            </div>
            
    """)

    whathappened = store.getvalue("whathappened")
    comments = store.getvalue("comments")
    search = store.getvalue("search")
    currentplace = store.getvalue("currentplace")
    vehiclemodel = store.getvalue("vehiclemodel")

    if search is not None:
        if useraddress == mechaddress and (whathappened or comments):
            price = f"""select {whathappened} from prizes where id=1 """
            cur.execute(price)
            prize = cur.fetchone()
            bigprice=prize[0]
            thirtpercent=int(bigprice) * 0.3
            print("""
                <table style="font-size:17px;" class="table super-table mt-4">
                    <thead>
                        <tr class="table-danger">
                            <th>Mechanic Name</th>
                            <th>Address</th>
                            <th>Phone</th>
                            <th>Problem</th>
                            <th>Price</th>
                            <th>Rating</th>
                            <th>Action</th>
                        </tr>    
                    </thead>
                    <tbody>
            """)

            for mech in mechanic:
                mechname = mech[1]
                mechphone = mech[5]
                mechid = mech[0]
                mechmail = mech[6]
                mechcount=f"""select finalstatus from problem where mechname='{mechname}' and finalstatus='solved'"""
                cur.execute(mechcount)
                count=cur.fetchall()
                counts=len(count)
                ratings = f"""select stars from problem where mechname='{mechname}' and finalstatus='solved'"""
                cur.execute(ratings)
                mechrate=cur.fetchall()
                total_stars = 0
                average=0
                for stars in mechrate:
                    if stars[0] and stars[0].isdigit():
                        total_stars += int(stars[0])
                        fullstars=total_stars
                        average=fullstars/int(counts)


                print(f"""
                    <tr>
                        <td>{mechname}</td>
                        <td>{mechaddress}</td>
                        <td>{mechphone}</td>
                        <td>{whathappened}</td>
                        <td>{bigprice}</td>
                        <td> <i class="fa-solid fa-star text-warning "></i> {int(average)}/5 </td>
                        <form method="post">
                            <td><button type="button" class="btn btn-success" data-bs-toggle="modal" data-bs-target="#paymentModal" onclick="setMechanicDetails('{mechid}', '{mechname}', '{mechmail}')"> Book Now</button></td>
                            <input type="hidden" value='{mech[0]}' name="mechid">
                            <input type="hidden" value='{mech[1]}' name="mechname">
                            <input type="hidden" value='{whathappened}' name="whathappened">
                            <input type="hidden" value='{comments}' name="comments">
                            <input type="hidden" value='{mechmail}' name="mechmail">
                            <input type="hidden" value='{currentplace}' name="currentplace">
                        </form>
                    </tr>
                """)

            print(f"""
                    </tbody>
                </table>
                </div>
            </div>
            
            
    <div class="modal fade" id="paymentModal" tabindex="-1" aria-labelledby="paymentModalLabel" aria-hidden="true">
        <div class="modal-dialog">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title" id="paymentModalLabel">Select Payment Method:</h5>
                    
                     
                    <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                </div>
                <div class="modal-body">
                <div class="w-100  mb-4"> <h4>Your 30 %  advance cost is &#8377; {int(thirtpercent)}</h4></div>
                    <form method="post" > 
                    
                    <div class="accordion-item a-item">
                    <h5 class="accordion-header">
                        <button class="accordion-button collapsed upi" type="button" data-bs-toggle="collapse" data-bs-target="#collapsefree" aria-expanded="false" aria-controls="collapsefree">
                            UPI
                        </button>
                    </h2>
                    <div id="collapsefree" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body a-body">
                                        <input type="text" class="form-control mt-4 " placeholder="Enter UPI ID"  name="upi" id="">
                        </div>
                    </div>
                </div>
                <div class="accordion-item a-item">
                    <h5 class="accordion-header a-header">
                        <button class="accordion-button upi collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapserree" aria-expanded="false" aria-controls="collapsefree">
                            Net Banking
                        </button>
                    </h2>
                    <div id="collapserree" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body a-body">
                     <div class="row g-3 " style="max-width: 100%;">

                <!-- Card Number -->
                <div class="col-md-6">
                    <label for="cardnumber" style="font-size:15px;">Card Number</label>
                    <input type="text" name="cardnumber"  style="font-size:15px; width:160px !important;" class="form-control" id="cardnumber">
                </div>

                <!-- CVV -->
                <div class="col-md-3">
                    <label for="cvv" style="font-size:15px;">CVV</label>
                    <input type="text" name="cvv"   style="width:80px !important;" class="form-control" id="cvv">
                </div>

                <!-- Valid Date -->
                <div class="col-md-3">
                    <label for="validdate" style="font-size:15px;">Valid Date</label>
                    <input type="text" name="validdate"  style="width:100px !important;" class="form-control" id="validdate">
                </div>

            </div>
                        </div>
                    </div>
                </div>
                    
                    
                        
                        <input type="hidden" name="mechid" id="mechid">
                        <input type="hidden" name="mechname" id="mechname">
                        <input type="hidden" name="mechmail" id="mechmail">
                        <input type="hidden" name="whathappened" value="{whathappened}">
                        <input type="hidden" name="vehiclemodel" value="{vehiclemodel}">
                        <input type="hidden" name="comments" value="{comments}">
                        <input type="hidden" name="currentplace" value="{currentplace}">
                        <input type="hidden" name="price" value="{bigprice}">
                        <div class="modal-footer">
                            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
                            <input type="submit" class="btn btn-primary me-5" value="Proceed" name="proceed">
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>

            </body>
            </html>
            """)

        else:
            print(f"""<script>
                        alert("Please select the categories!");
                        location.href="help.py?id={userid}";
                    </script>""")


    proceed = store.getvalue("proceed")

    if proceed is not None:
        whathappened = store.getvalue("whathappened")
        vehiclemodel = store.getvalue("vehiclemodel")
        bigprice = store.getvalue("price")
        upi = store.getvalue("upi")
        cardnum = store.getvalue("cardnumber")
        cvv = store.getvalue("cvv")
        validdate = store.getvalue("validdate")
        floatprice=float(bigprice)
        ninetypercent=int(floatprice * 0.9)
        tenpercent=int(floatprice * 0.1)
        mechname=mechanic[0][1]
        mechmail=mechanic[0][6]
        mechid=mechanic[0][0]
        current_time = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
        paymethod=store.getvalue("paymethod")
        comments = store.getvalue("comments")
        fromadd = 'jananiasha08@gmail.com'
        password2 = 'ubgz fccw loih epib'
        toadd = mechmail
        subject = "Request given by driver"
        body = f"Hello {mechname}!. A driver stucked in {currentplace}. The problem is {whathappened} and he needs your assisance."
        msg = f"Subject: {subject}\n\n{body}"
        server = smtplib.SMTP('smtp.gmail.com:587')
        server.ehlo()
        server.starttls()
        server.login(fromadd, password2)
        server.sendmail(fromadd, toadd, msg)
        server.quit()
        insert=f"""insert into problem (userid, mechanicid, userstatus, problem1,problem2,stuckedarea,username,mechname,paymethod,price,ninetypercent,tenpercent,requestedtime,upiid,cardnumber,cvv,validdate,vehiclemodel) values ('{userid}','{mechid}','stucked','{whathappened}','{comments}','{currentplace}','{username}','{mechname}','{paymethod}','{bigprice}','{ninetypercent}','{tenpercent}','{current_time}','{upi}','{cardnum}','{cvv}','{validdate}','{vehiclemodel}') """
        cur.execute(insert)
        con.commit()
        updateuser=f"""update userreg set status='stucked' where id='{userid}'"""
        cur.execute(updateuser)
        con.commit()
        updatemech=f"""update mechreg set status='booked' where id='{mechid}' """
        cur.execute(updatemech)
        con.commit()
        print(f"""<script>alert("Your problems was requested to {mechname}. Please wait for few minutes");
                              location.href="help.py?id={userid}"; </script>""")

else:
    mech=f"""select * from problem where userid='{userid}' and userstatus='stucked' and mechstatus=''"""
    cur.execute(mech)
    mechdetails=cur.fetchall()
    if mechdetails:
        problem=mechdetails[0][4]
        area=mechdetails[0][6]
        mechname=mechdetails[0][8]
        status=mechdetails[0][3]
        vehiclemodel=mechdetails[0][26]

        mech = f"""select profilepicture,city from mechreg where firstname='{mechname}'"""
        cur.execute(mech)
        mechdetails = cur.fetchone()

        print(f"""
            <div class="main-content justify-content-center align-items-center">
                <table style="font-size:17px;" class="table table-striped table-dark table-bordered ">
            <thead>
                <tr class="table-secondary">
                    <th scope="col">Your problem</th>
                    <th scope="col">Vehicle model</th>
                    <th scope="col">Stucked city</th>
                    <th scope="col">Stucked Area</th>
                    <th scope="col">Mechanic name</th>
                    <th scope="col">Mechanic profile</th>
                    <th scope="col">Status</th>
                    </tr>
            </thead>
            <tbody>
                <tr>
                    <td scope="row">{problem}</td>
                    <td>{vehiclemodel}</td>
                    <td>{mechdetails[1]}</td>
                    <td>{area}</td>
                    <td>{mechname}</td>
                    <td><img src="./assets/{mechdetails[0]}" width="80px"></td>
                    <td><span class="badge text-bg-warning">{status}</span></td>
                   
                </tr>
            </tbody>
        </table>
            </div>
        """)

    else:
        user_query = f"""select * from userreg where id='{userid}' and status='' """
        cur.execute(user_query)
        details = cur.fetchall()

        if details:
            username = details[0][1]
            useraddress = details[0][8]
            price = f"""select * from prizes where id=1"""
            cur.execute(price)
            prize = cur.fetchall()
            tire = prize[0][1]
            heat = prize[0][2]
            brake = prize[0][3]
            battery = prize[0][4]
            electical = prize[0][5]
            fluid = prize[0][6]
            print(f"""
                <div class="col-md-9 col-lg-10 main-content ms-1 rounded-2">
                <div class="container">
                <div class="row">
                <div class="col-md-4">
                    <form method="post">

                        <h2 class="ms-5 mt-4">What happened to your vehicle?</h2>
                        <select name="whathappened" class="form-select  w-50 ms-5 mt-3">
                            <option value="">Select here</option>
                            <option value="flattire">Flat Tire  -   &#8377;{tire}</option>
                            <option value="overheating_engine">Overheating Engine  -   &#8377;{heat}</option>
                            <option value="break_failure">Brake Failure  -   &#8377;{brake}</option>
                            <option value="battery_issue">Battery Issues  -   &#8377;{battery}</option>
                            <option value="electrical_issues">Electrical Issues  -   &#8377;{electical}</option>
                            <option value="fluid_leaks">Fluid Leaks  -   &#8377;{fluid}</option>
                        </select>
                        </div>

                        <div class="col-md-4 text-center">
                        <h4 class="ms-5 or mt-5">(OR)</h4>
                        </div>

                        <div class="col-md-4">
                        <h2 class=" mt-4 mb-3 ">Write your problem below</h2>
                        <div class="form-floating">
                            <textarea class="form-control control2 w-50 h-50 bg-light" name="comment" placeholder="leave a comment"></textarea>
                            <label for="floatingTextarea" class="ms-5">Comments</label>
                        </div>
                        </div>
                        </div>
                        <div class="row mx-auto">
                         <label class="form-label ms-5  mt-5">Enter your vehicle model</label>
                        <input type="text" name="vehiclemodel" required class="form-control ms-5 w-25">
                         <label class="form-label ms-5 mt-4">Enter your current place</label>
                        <input type="text" name="currentplace" required class="form-control h-25  ms-5 w-25"></div>
                        <div class="row mx-auto">
                        <input type="submit" name="search" class="btn mech w-25 float-start btn-dark  ms-5 mt-5" value="Search for mechanic">
                    </form>
                    </div>

            """)

            whathappened = store.getvalue("whathappened")
            comments = store.getvalue("comments")
            search = store.getvalue("search")
            currentplace = store.getvalue("currentplace")
            vehiclemodel = store.getvalue("vehiclemodel")

            if search is not None:
                if useraddress == mechaddress and (whathappened or comments):
                    price = f"""select {whathappened} from prizes where id=1 """
                    cur.execute(price)
                    prize = cur.fetchone()
                    bigprice = prize[0]
                    thirtpercent = int(bigprice) * 0.3
                    print("""
                        <table class="table super-table mt-4">
                            <thead>
                                <tr class="table-danger">
                                    <th>Mechanic Name</th>
                                    <th>Address</th>
                                    <th>Phone</th>
                                    <th>Problem</th>
                                    <th>Price</th>
                                    <th>Rating</th>
                                    <th>Action</th>
                                </tr>    
                            </thead>
                            <tbody>
                    """)

                    for mech in mechanic:
                        mechname = mech[1]
                        mechphone = mech[5]
                        mechid = mech[0]
                        mechmail = mech[6]
                        mechcount = f"""select finalstatus from problem where mechname='{mechname}' and finalstatus='solved'"""
                        cur.execute(mechcount)
                        count = cur.fetchall()
                        counts = len(count)
                        ratings = f"""select stars from problem where mechname='{mechname}' and finalstatus='solved'"""
                        cur.execute(ratings)
                        mechrate = cur.fetchall()
                        total_stars = 0
                        for stars in mechrate:
                            if stars[0] and stars[0].isdigit():
                                total_stars += int(stars[0])
                                fullstars = total_stars
                                average = fullstars / int(counts)

                        print(f"""
                            <tr>
                                <td>{mechname}</td>
                                <td>{mechaddress}</td>
                                <td>{mechphone}</td>
                                <td>{whathappened}</td>
                                <td>{bigprice}</td>
                                <td> <i class="fa-solid fa-star text-warning "></i> {int(average)}/5 </td>
                                <form method="post">
                                    <td><button type="button" class="btn btn-success" data-bs-toggle="modal" data-bs-target="#paymentModal" onclick="setMechanicDetails('{mechid}', '{mechname}', '{mechmail}')"> Book Now</button></td>
                                    <input type="hidden" value='{mech[0]}' name="mechid">
                                    <input type="hidden" value='{mech[1]}' name="mechname">
                                    <input type="hidden" value='{whathappened}' name="whathappened">
                                    <input type="hidden" value='{comments}' name="comments">
                                    <input type="hidden" value='{mechmail}' name="mechmail">
                                    <input type="hidden" value='{currentplace}' name="currentplace">
                                </form>
                            </tr>
                        """)

                    print(f"""
                            </tbody>
                        </table>
                        </div>
                    </div>


            <div class="modal fade" id="paymentModal" tabindex="-1" aria-labelledby="paymentModalLabel" aria-hidden="true">
                <div class="modal-dialog">
                    <div class="modal-content">
                        <div class="modal-header">
                            <h5 class="modal-title" id="paymentModalLabel">Select Payment Method:</h5>


                            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                        </div>
                        <div class="modal-body">
                        <div class="w-100  mb-4"> <h4>Your 30 %  advance cost is &#8377; {int(thirtpercent)}</h4></div>
                            <form method="post" > 

                            <div class="accordion-item a-item">
                            <h5 class="accordion-header">
                                <button class="accordion-button collapsed upi" type="button" data-bs-toggle="collapse" data-bs-target="#collapsefree" aria-expanded="false" aria-controls="collapsefree">
                                    UPI
                                </button>
                            </h2>
                            <div id="collapsefree" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                                <div class="accordion-body a-body">
                                                <input type="text" class="form-control mt-4 " placeholder="Enter UPI ID"  name="upi" id="">
                                </div>
                            </div>
                        </div>
                        <div class="accordion-item a-item">
                            <h5 class="accordion-header a-header">
                                <button class="accordion-button upi collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapserree" aria-expanded="false" aria-controls="collapsefree">
                                    Net Banking
                                </button>
                            </h2>
                            <div id="collapserree" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                                <div class="accordion-body a-body">
                             <div class="row g-3 " style="max-width: 100%;">

                        <!-- Card Number -->
                        <div class="col-md-6">
                            <label for="cardnumber" style="font-size:15px;">Card Number</label>
                            <input type="text" name="cardnumber"  style="font-size:15px; width:160px !important;" class="form-control" id="cardnumber">
                        </div>

                        <!-- CVV -->
                        <div class="col-md-3">
                            <label for="cvv" style="font-size:15px;">CVV</label>
                            <input type="text" name="cvv"   style="width:80px !important;" class="form-control" id="cvv">
                        </div>

                        <!-- Valid Date -->
                        <div class="col-md-3">
                            <label for="validdate" style="font-size:15px;">Valid Date</label>
                            <input type="text" name="validdate"  style="width:100px !important;" class="form-control" id="validdate">
                        </div>

                    </div>
                                </div>
                            </div>
                        </div>



                                <input type="hidden" name="mechid" id="mechid">
                                <input type="hidden" name="mechname" id="mechname">
                                <input type="hidden" name="mechmail" id="mechmail">
                                <input type="hidden" name="whathappened" value="{whathappened}">
                                <input type="hidden" name="vehiclemodel" value="{vehiclemodel}">
                                <input type="hidden" name="comments" value="{comments}">
                                <input type="hidden" name="currentplace" value="{currentplace}">
                                <input type="hidden" name="price" value="{bigprice}">
                                <div class="modal-footer">
                                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
                                    <input type="submit" class="btn btn-primary me-5" value="Proceed" name="proceed">
                                </div>
                            </form>
                        </div>
                    </div>
                </div>
            </div>

                    </body>
                    </html>
                    """)

                else:
                    print(f"""<script>
                                alert("Please select the categories!");
                                location.href="help.py?id={userid}";
                            </script>""")

            proceed = store.getvalue("proceed")

            if proceed is not None:
                whathappened = store.getvalue("whathappened")
                vehiclemodel = store.getvalue("vehiclemodel")
                bigprice = store.getvalue("price")
                upi = store.getvalue("upi")
                cardnum = store.getvalue("cardnumber")
                cvv = store.getvalue("cvv")
                validdate = store.getvalue("validdate")
                floatprice = float(bigprice)
                ninetypercent = int(floatprice * 0.9)
                tenpercent = int(floatprice * 0.1)
                mechname = mechanic[0][1]
                mechmail = mechanic[0][6]
                mechid = mechanic[0][0]
                current_time = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
                paymethod = store.getvalue("paymethod")
                comments = store.getvalue("comments")
                fromadd = 'jananiasha08@gmail.com'
                password2 = 'ubgz fccw loih epib'
                toadd = mechmail
                subject = "Request given by driver"
                body = f"Hello {mechname}!. A driver stucked in {currentplace}. The problem is {whathappened} and he needs your assisance."
                msg = f"Subject: {subject}\n\n{body}"
                server = smtplib.SMTP('smtp.gmail.com:587')
                server.ehlo()
                server.starttls()
                server.login(fromadd, password2)
                server.sendmail(fromadd, toadd, msg)
                server.quit()
                insert = f"""insert into problem (userid, mechanicid, userstatus, problem1,problem2,stuckedarea,username,mechname,paymethod,price,ninetypercent,tenpercent,requestedtime,upiid,cardnumber,cvv,validdate,vehiclemodel) values ('{userid}','{mechid}','stucked','{whathappened}','{comments}','{currentplace}','{username}','{mechname}','{paymethod}','{bigprice}','{ninetypercent}','{tenpercent}','{current_time}','{upi}','{cardnum}','{cvv}','{validdate}','{vehiclemodel}') """
                cur.execute(insert)
                con.commit()
                updateuser = f"""update userreg set status='stucked' where id='{userid}'"""
                cur.execute(updateuser)
                con.commit()
                updatemech = f"""update mechreg set status='booked' where id='{mechid}' """
                cur.execute(updatemech)
                con.commit()
                print(f"""<script>alert("Your problems was requested to {mechname}. Please wait for few minutes");
                                      location.href="help.py?id={userid}"; </script>""")
