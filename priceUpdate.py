#!"C:\Users\acer\AppData\Local\Programs\Python\Python311\python.exe"
print("content-type:text/html \r\n\r\n")
import pymysql, cgi, cgitb

cgitb.enable()
store = cgi.FieldStorage()
con = pymysql.connect(host="localhost", password="", user="root", database="quickfix")
cur = con.cursor()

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
            transition: all ease 0.6s;

        }

        .nav-link:hover {
            background-color: #083D77;
            color: #ffffff !important;
            border-radius: 4px;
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
        .accordion-button{
            box-shadow: none !important;
        }

        .main-header h1 {
            margin-left: -150px;
            text-align: center;
            flex-grow: 1;
        }
        .accordion-button{
            box-shadow: none !important;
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
            border-radius: 10px !important;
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
        
          form {
        width: 100%;
        max-width: 600px;
        margin: 0 auto; /* Center the form horizontally */
    }

    .form-group {
        margin-bottom: 20px; /* Add space between form groups */
    }

    .form-inline .col-form-label {
        text-align: right;
        padding-right: 15px; /* Align labels to the right with some spacing */
    }

    .form-control {
        width: 135px; /* Make input fields full width */
    }
     .form-control:focus {
        outline: none; 
        border-color: #28a745; 
        box-shadow: 0 0 5px rgba(40, 167, 69, 0.5);
    }

    .form-inline .col-sm-4 {
        padding-right: 15px; /* Add space between input and button */
    }

    .btn {
        width: 100%;
    }
    .btn:hover {
        width: 100%;
        border-color: #28a745; 
        box-shadow: 0 0 5px rgba(40, 167, 69, 0.9);
    }

    </style>
</head>

<body>
    <div class="main-header">
        <a href="#"><img src="./assets/logo.png" width="350px"></a>
        <h1> Price List </h1>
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
                        <button class="accordion-button  collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapseTwo" aria-expanded="false" aria-controls="collapseTwo">
                            Registration requests
                        </button>
                    </h2>
                    <div id="collapseTwo" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./adminMechRequests.py" class="text-decoration-none text">Mechanic Requests</a>
                        </div>
                    </div>
                </div>
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed " type="button" data-bs-toggle="collapse" data-bs-target="#collapseThree" aria-expanded="false" aria-controls="collapseThree">
                            Current Problems
                        </button>
                    </h2>
                    <div id="collapseThree" class="accordion-collapse collapse " data-bs-parent="#accordionExample">
                        <div class="accordion-body border-none">
                            <a href="./adminpending.py"   class="text-decoration-none text ">Pending Requests</a>
                            <a href="./adminactive.py"  class="text-decoration-none text" >Active Requests</a>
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
                        <button class="accordion-button collapsed active "  type="button" data-bs-toggle="collapse" data-bs-target="#collapseFive" aria-expanded="false" aria-controls="collapseFive">
                           Revenue
                        </button>
                    </h2>
                    <div id="collapseFive" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./priceUpdate.py" style="color: #083D77;" class="text-decoration-none text">Price Settings</a>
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

print("""     <h3 class="me-5 text-center mb-5  mt-3">Update Service Prices</h3>
        
            <form method="post">
    <div class="form-group row mb-3">
        <label for="service1" class="col-sm-4 col-form-label align-label">Flat tire</label> 
        <div class="col-sm-4 d-flex align-items-center">
            <label for="price1" class="me-2">Price:</label>
            <input type="number" class="form-control" id="price1" name="price1" placeholder="Enter price">
        </div>
        <div class="col-sm-4 d-flex justify-content-start align-items-center">
            <input type="submit" class="btn btn-success w-50 ms-4" name="flattire" value="Update">
        </div>
    </div>
    
    <div class="form-group row mb-3">
        <label for="service2" class="col-sm-4 col-form-label align-label">Overheating Engine</label> 
        <div class="col-sm-4 d-flex align-items-center">
            <label for="price2" class="me-2">Price:</label>
            <input type="number" class="form-control" id="price2" name="price2" placeholder="Enter price">
        </div>
        <div class="col-sm-4 d-flex justify-content-start align-items-center">
            <input type="submit" class="btn btn-success w-50 ms-4" name="overheating_engine" value="Update">
        </div>
    </div>

    <div class="form-group row mb-3">
        <label for="service3" class="col-sm-4 col-form-label align-label">Brake Failure</label> 
        <div class="col-sm-4 d-flex align-items-center">
            <label for="price3" class="me-2">Price:</label>
            <input type="number" class="form-control" id="price3" name="price3" placeholder="Enter price">
        </div>
        <div class="col-sm-4 d-flex justify-content-start align-items-center">
            <input type="submit" class="btn btn-success w-50 ms-4" name="break_failure" value="Update">
        </div>
    </div>

    <div class="form-group row mb-3">
        <label for="service4" class="col-sm-4 col-form-label align-label">Battery Issue</label> 
        <div class="col-sm-4 d-flex align-items-center">
            <label for="price4" class="me-2">Price:</label>
            <input type="number" class="form-control" id="price4" name="price4" placeholder="Enter price">
        </div>
        <div class="col-sm-4 d-flex justify-content-start align-items-center">
            <input type="submit" class="btn btn-success w-50 ms-4" name="battery_issue" value="Update">
        </div>
    </div>

    <div class="form-group row mb-3">
        <label for="service5" class="col-sm-4 col-form-label align-label">Electrical Issue</label> 
        <div class="col-sm-4 d-flex align-items-center">
            <label for="price5" class="me-2">Price:</label>
            <input type="number" class="form-control" id="price5" name="price5" placeholder="Enter price">
        </div>
        <div class="col-sm-4 d-flex justify-content-start align-items-center">
            <input type="submit" class="btn btn-success w-50 ms-4" name="electrical_issues" value="Update">
        </div>
    </div>

    <div class="form-group row mb-3">
        <label for="service6" class="col-sm-4 col-form-label align-label">Fluid Leaks</label> 
        <div class="col-sm-4 d-flex align-items-center">
            <label for="price6" class="me-2">Price:</label>
            <input type="number" class="form-control" id="price6" name="price6" placeholder="Enter price">
        </div>
        <div class="col-sm-4 d-flex justify-content-start align-items-center">
            <input type="submit" class="btn btn-success w-50 ms-4" name="fluid_leaks" value="Update">
        </div>
    </div>
</form>
</div>
    </div>
</body>
</html>""")

price1=store.getvalue("price1")
price2=store.getvalue("price2")
price3=store.getvalue("price3")
price4=store.getvalue("price4")
price5=store.getvalue("price5")
price6=store.getvalue("price6")

flattire=store.getvalue("flattire")
if flattire!=None:
    update = f"""update prizes set  flattire='{price1}' where id=1 """
    cur.execute(update)
    con.commit()
    print(f"""<script>alert("Price updated!")
                                location.href="./priceUpdate.py"</script>""")

overheating_engine=store.getvalue("overheating_engine")
if overheating_engine!=None:
    update = f"""update prizes set  overheating_engine='{price2}' where id=1 """
    cur.execute(update)
    con.commit()
    print(f"""<script>alert("Price updated!")
                                location.href="./priceUpdate.py"</script>""")

break_failure = store.getvalue("break_failure")
if break_failure!= None:
    update = f"""update prizes set  break_failure='{price3}' where id=1 """
    cur.execute(update)
    con.commit()
    print(f"""<script>alert("Price updated!")
                                location.href="./priceUpdate.py"</script>""")
battery_issue = store.getvalue("battery_issue")
if battery_issue != None:
    update = f"""update prizes set  battery_issue='{price4}' where id=1 """
    cur.execute(update)
    con.commit()
    print(f"""<script>alert("Price updated!")
                                location.href="./priceUpdate.py"</script>""")
electrical_issues = store.getvalue("electrical_issues")
if electrical_issues != None:
    update = f"""update prizes set  electrical_issues='{price5}' where id=1 """
    cur.execute(update)
    con.commit()
    print(f"""<script>alert("Price updated!")
                                location.href="./priceUpdate.py"</script>""")
fluid_leaks = store.getvalue("fluid_leaks")
if fluid_leaks != None:
    update = f"""update prizes set  fluid_leaks='{price6}' where id=1 """
    cur.execute(update)
    con.commit()
    print(f"""<script>alert("Price updated!")
                                location.href="./priceUpdate.py"</script>""")
