#!"C:\Users\acer\AppData\Local\Programs\Python\Python311\python.exe"
print("content-type:text/html \r\n\r\n")
import pymysql, cgi, cgitb

cgitb.enable()
store = cgi.FieldStorage()
con = pymysql.connect(host="localhost", password="", user="root", database="quickfix")
cur = con.cursor()
userid=store.getvalue("id")

query=f"""select * from userreg where id='{userid}'"""
cur.execute(query)
q=cur.fetchall()
print("""

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>user edit details</title>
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
            width: auto;
            padding: 20px;
        }

        .side-nav1 {
            font-size: 20px;
            font-weight: 500;
        }
        .form-control{
                   
        
        }
        .form-control:focus {
        outline: none; 
        border-color: #28a745; 
        box-shadow: 0 0 5px rgba(40, 167, 69, 0.5);
         background-color: #FFF8F0;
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
            border-radius:10px !important;
            display: block;
            font-size: 17px; /* Make all text the same size */
            transition: all ease 0.6s;
            font-weight: 500;
        }

        .nav-link:hover {
            background-color: #083D77 !important;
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

         span{
    color: rgb(49, 124, 209);
    font-weight: 400;
    margin-left: 6px;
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

    </style>
</head>

<body>
    <div class="main-header">
        <a href="#"><img src="./assets/logo.png" width="350px"></a>
        <h1>Edit user details</h1>
        <a class="logout-btn text-decoration-none" href="./adminLogin.py" >Logout</a>
    </div>

    <div class="container-fluid mt-3 flex-grow-1 d-flex">
        <div class="col-md-3 col-lg-2 d-flex flex-column rounded-2 p-3" id="sidebar">
            <div class="accordion" id="accordionExample">
                <div class="accordion-item">   
                    <a class="nav-link " style="background-color: #FFF8F0;" href="./adminDashboard.py">
                       Dashboard
                    </a>
                </div>
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapseTwo" aria-expanded="false" aria-controls="collapseTwo">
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
                        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFour" aria-expanded="false" aria-controls="collapseFour">
                            Completed Problems
                        </button>
                    </h2>
                    <div id="collapseFour" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./admincompleted.py" class="text-decoration-none text">Completed Requests</a>
                            <a href="./admincancelled.py" class="text-decoration-none text">Cancelled Requests</a>
                        </div>
                    </div>
                </div>
                <div class="accordion-item ">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed "  type="button" data-bs-toggle="collapse" data-bs-target="#collapseFive" aria-expanded="false" aria-controls="collapseFive">
                            Update Price
                        </button>
                    </h2>
                    <div id="collapseFive" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./priceUpdate.py" class="text-decoration-none text">Price Settings</a>
                            <a href="./adminRevenue.py"  class="text-decoration-none text">My revenue</a>
                        </div>
                    </div>
                </div>
                 <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed active" style="color: #FFF8F0;" type="button" data-bs-toggle="collapse" data-bs-target="#collapsesix" aria-expanded="false" aria-controls="collapsesix">
                        Profile
                        </button>
                    </h2>
                    <div id="collapsesix" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./userProfile.py"   class="text-decoration-none text">User Profile</a>
                            <a href="./mechanicProfile.py" style="color: #083D77;" class="text-decoration-none text">Mechanic Profile</a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
          <div class="col-md-9 col-lg-10 main-content ms-1 rounded-2">""")

for i in q:
    print(f"""

              <form method="post" enctype="multipart/form-data">
              <h3 class="mb-3">Personal</h3>
                <div class="row">
                  <div class="col-md-4"><label for="">First name</label><input type="text" name="fname" value="{q[0][1]}" class="form-control" placeholder="Firstname" id=""></div>
                  <div class="col-md-4"><label for="">Last name</label><input type="text" name="lname"  value="{q[0][2]}" class="form-control" placeholder="Lastname" id=""></div>
                  <div class="col-md-4 "><label for="">DOB</label><input type="date"  value="{q[0][3]}"  name="dob" class="form-control" placeholder="" id=""></div>
                </div>
                <div class="row mt-5 mb-5">
                 <div class="col-md-4"><label for="">Gender</label><input name="gender" class="form-control"  value="{q[0][4]}" type="text" >
                  </div>
                <div class="col-md-4"><label for="">Phone </label><input type="text"  value="{q[0][5]}"  name="email" class="form-control" placeholder="Email" id=""></div>
                <div class="col-md-4"><label for="">Email</label><input type="text" value="{q[0][6]}"  name="phone" class="form-control" placeholder="Phone" id=""></div>
              </div>

             <h3>Address</h3>
              <div class="row mt-4">
                <div class="col-md-4"><label for="">Address line1</label><input type="text" value="{q[0][7]}"  name="address1" class="form-control" placeholder="Address line1" id=""></div>
                <div class="col-md-4"><label for="">Address line2</label><input type="text"  value="{q[0][8]}"  name="address2" class="form-control" placeholder="Address line2" id=""></div>
                <div class="col-md-4"><label for="">Zipcode</label><input value="{q[0][9]}"  class="form-control" name="city">
                  </div>
              </div>
              
              
              <div class="row mt-3 mb-5 ">
                <div class="col-md-4"><label for="">City</label><input type="text" value="{q[0][10]}"  name="zipcode" class="form-control" placeholder="Zipcode" id=""></div>
                <div class="col-md-4"><label for="">State</label><input type="text" name="state" value="{q[0][11]}"   class="form-control">
                  </div>
                <div class="col-md-4"><label for="">Country</label><input type="text" value="{q[0][12]}"  name="country" class="form-control" placeholder="Country" id=""></div>
              </div>
              <h3 class="mt-5">Vehicle details</h3>
              <div class="row mt-4">
                <div class="col-md-4"><label for="">Vehicle type</label><input type="text" value="{q[0][13]}"  name="vtype" class="form-control" placeholder="Address line1" id=""></div>
                <div class="col-md-4"><label for="">vehicle modal</label><input type="text"  value="{q[0][14]}"  name="vmodel" class="form-control" placeholder="Address line2" id=""></div>
                <div class="col-md-4"><label for="">Registered number</label><input value="{q[0][15]}"  class="form-control" name="vreg">
                  </div>
              </div>
              <div class="row mt-4">
                <div class="col-md-4"><label for="">License</label><input type="text" value="{q[0][16]}"  name="license" class="form-control" placeholder="Address line1" id=""></div>
                <div class="col-md-4"><label for="">Profile picture</label><input type="text"  value="{q[0][19]}"  name="profile" class="form-control" placeholder="Address line2" id=""></div>
              </div>

              
               <div class="row mt-5">
              <div class="col-md-3 ">
                            <label for="">User ID</label><input class="form-control" value="{q[0][17]}"   name="idd">
                 </div>
              <div class="col-md-3">
              <label  mb-1">Password</label>
                <input class="form-control" value="{q[0][18]}"  name="pwd">  
                <input  type="submit" class="btn btn-primary mt-3 " value="Update password now" name="updatepwd" >  
              </div>    
            </div>    
              <div class="d-flex justify-content-center mt-5 ">
              <a href="./userProfile.py" class="btn btn-danger me-5 ">Back</a>
              <input class="btn btn-primary" value="Update" type="submit" name="submit" >
             <input type="hidden" value="{userid}" name="id2" >
            </div>
            </form>
</body></html>""")

    submit = store.getvalue("submit")
    if submit != None:
            fname = store.getvalue("fname")
            id2 = store.getvalue("id2")
            lname = store.getvalue("lname")
            dob = store.getvalue("dob")
            gender = store.getvalue("gender")
            mail = store.getvalue("email")
            phone = store.getvalue("phone")
            add1 = store.getvalue("address1")
            add2 = store.getvalue("address2")
            city = store.getvalue("city")
            zip = store.getvalue("zipcode")
            state = store.getvalue("state")
            country = store.getvalue("country")
            vtype = store.getvalue("vtype")
            vmodel = store.getvalue("vmodel")
            vreg = store.getvalue("vreg")
            license = store.getvalue("license")
            profile = store.getvalue("profile")
            userid = store.getvalue("idd")
            pwd = store.getvalue("pwd")
            update = f"""UPDATE userreg SET firstname='{fname}',lastname='{lname}',dob='{dob}',gender='{gender}',mail='{mail}',phone='{phone}',address1='{add1}',address2='{add2}',city='{city}',zipcode='{zip}',state='{state}',country='{country}',username='{userid}',password='{pwd}',vehicletype='{vtype}',vehiclemodel='{vmodel}',vehicleregnumber='{vreg}',license='{license}',profilepicture='{profile}' WHERE id='{id2}' """
            cur.execute(update)
            con.commit()
            print(f"""
            <script>alert("Updated!")
            location.href="userProfile.py?id={userid}"
            </script>""")

pwdupdate=store.getvalue("updatepwd")
id2 = store.getvalue("id2")
if pwdupdate != None:
        pwd = store.getvalue("pwd")
        pwd2=f"""update userreg set password='{pwd}', blockstatus='blocked' where id='{id2}'"""
        cur.execute(pwd2)
        con.commit()
        print(f"""
                    <script>alert("Password updated and user has been blocked permenantly!")
                    location.href="userProfile.py?id={userid}"
                    </script>""")