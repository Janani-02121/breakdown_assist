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
    <title>Breakdown Assist</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH" crossorigin="anonymous">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz" crossorigin="anonymous"></script>
    <script src="https://unpkg.com/boxicons@2.1.4/dist/boxicons.js"></script>
        <link href='https://unpkg.com/boxicons@2.1.4/css/boxicons.min.css' rel='stylesheet'>
        <link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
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
           overflow-x: hidden !important;
            font-size: 22px;
            height: 100vh;
        }
    
        .main-header {
            position: fixed;
            width: 100%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px ;
            
        }

        .main-header h1 {
            margin-left: -150px;
            text-align: center;
            flex-grow: 1;
        }
   
        .main-header img {
            max-width: 350px;
            margin-top: -15px !important;
        }
       
      
        .navbar {
            background-color: #FFF8F0 !important;
            position: fixed;
            width: 100%;
            height: 100px !important;
            z-index: 1000;
            box-shadow: 0px 8px 16px 0px rgba(0, 0, 0, 0.2);
        }
    
  
.dropdown {
    position: relative;
    display: inline-block;
    margin-left: auto;
    margin-right: 20px;
}

.dropbtn {
    background-color: #4CAF50;
    color: white;
    padding: 10px;
    font-size: 15px;
    height: 40px !important;
    border: none;
    cursor: pointer;
    border-radius: 8px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    transition: all ease 0.3s;
}

.dropbtn:hover {
    background-color: #45a049;
}

.dropdown-content {
    display: none !important;
    position: absolute;
    background-color: #FFF8F0;
    min-width: 300px; 
    box-shadow: 0px 8px 16px 0px rgba(0, 0, 0, 0.2);
    z-index: 1;
    border-radius: 8px;
    overflow: hidden;
    right: 0;
    padding: 10px;
    display: flex; 
    font-size:15px;
    justify-content: space-between; 
    
}

.dropdown-column {
    width: 48%; /* Adjust width for each column */
}

.dropdown-column h6 {
    margin-bottom: 10px;
    font-weight: 600;
    color: #083D77; /* Heading color */
}

.dropdown-column a {
    color: black;
    padding: 8px 16px;
    text-decoration: none;
    display: block;
    transition: background-color 0.3s ease;
}

.dropdown-column a:hover {
    background-color: #f1f1f1;
}

.dropdown:hover .dropdown-content {
    display: flex !important;
    transition: all ease 0.6s !important;
}


  /* Carousel styling */
        .carousel {
            margin-top: 50px; /* Add space between search bar and carousel */
        }

        .carousel-control-prev-icon, .carousel-control-next-icon {
            background-color: #dac8c8;
            border-radius: 50%;
            padding: 15px;
            transition: transform 0.3s ease-in-out, box-shadow 0.3s ease-in-out;
        }

        .carousel-control-prev-icon:hover, .carousel-control-next-icon:hover {
            transform: scale(1.2) rotate(360deg);
            box-shadow: 0 0 20px rgba(218, 200, 200, 0.5);
        }

        .carousel-control-prev-icon::before, .carousel-control-next-icon::before {
            content: "";
            position: absolute;
            width: 100%;
            height: 100%;
            border-radius: 50%;
            box-shadow: 0 0 10px rgba(255, 255, 255, 0.3);
            transition: all 0.3s ease;
        }

        .carousel-control-prev-icon:hover::before, .carousel-control-next-icon:hover::before {
            box-shadow: 0 0 20px rgba(255, 255, 255, 0.6);
        }

 .headline {
            text-align: center;
            font-size: 36px;
            font-weight: 700;
            margin-top: 120px;
            margin-bottom: 20px;
            color: #de7112;
        }

        /* Search bar styles */
        .searchbar-container {
            display: flex;
            justify-content: center;
            margin-bottom: 50px;
        }

        .searchbar {
            width: 80%;
            background-color: #FFF8F0;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
            padding: 20px;
            display: flex;
            gap: 15px;
            justify-content: center;
        }

        .searchbar input[type="search"] {
            width: 100%;
            padding: 12px;
            border: 1px solid #000000;
            border-radius: 5px;
            font-size: 18px;
            outline: none;
        }
       .searchbar input[type="search"]:focus {
    outline: 2px solid #4CAF50; /* Add custom outline when focused */
    box-shadow: 0 0 10px rgba(76, 175, 80, 0.5); /* Optional: Add a glowing effect */
}

/* Search button initial styling */
.button {
    padding: 12px 20px;
    background-color: #FF5722;
    color: white;
    border: none;
    border-radius: 5px;
    font-size: 18px;
    cursor: pointer;
    transition: background-color 0.3s ease, transform 0.3s ease; /* Add transition for hover effect */
}

/* Hover effect for search button */
.button:hover {
    background-color: #E64A19;
    transform: scale(1.05); /* Slightly enlarge the button on hover */
}

/* Animation for button when clicked */
.button:active {
    transform: scale(0.95); /* Slightly shrink the button when clicked */
    background-color: #E64A19; /* Darker shade when clicked */
}



/* Apply the pulse animation on button hover */
.button:hover {
    background-color: #FF5722;
}

</style>
</head>

<body>
  <nav class="navbar navbar-expand-lg bg-body-tertiary mb-5">
  <div class="container-fluid ">
    <a class="navbar-brand" href="#"><img src="./assets/logo.png" width="350px" alt=""></a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNavDropdown" aria-controls="navbarNavDropdown" aria-expanded="false" aria-label="Toggle navigation">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse mx-auto" id="navbarNavDropdown">
      
      <div class="dropdown float-end me-5">
        <button class="dropbtn mt-3">Register | Login</button>
        <div class="dropdown-content">
            <div class="dropdown-column">
                <h6 class="text2">Register</h6>        
                <a href="./usereg.py">Users</a>
                <a href="./mechreg.py">Mechanic</a>
            </div>
            <div class="dropdown-column">
                <h6 class="text2">Login</h6>
                <a href="./adminLogin.py">Admin</a>
                <a href="./userLogin.py">User</a>                 
                <a href="./mechLogin.py">Mechanic</a>
            </div>
        </div>
    </div>
    </div>
  </div>
</nav> 


 <h1 class="headline">Find Nearby Mechanics and Get Quick Fixes!</h1>


  <div class="container mt-2 searchbar-container">
    <form class="searchbar" method="post" >
      <input class="form-control me-2" type="search" placeholder="Enter your City" name="city" aria-label="Search">
      <input class="form-control me-2" type="search" name="area" placeholder="Enter your current area" aria-label="Search">
      <input class="btn btn-secondary button" name="search" type="submit" value="Search">
    </form>
  </div>""")

search=store.getvalue("search")
if search !=None:
        city=store.getvalue("city")
        area=store.getvalue("area")
        mech=f"""select * from mechreg where city='{city}' and address2='{area}' and status=''"""
        cur.execute(mech)
        mechdetails=cur.fetchall()
        print(""" <table class="table w-75 mx-auto table-striped table-dark table-bordered ">
        <thead>
            <tr class="table-secondary">
                <th scope="col">Mechanic name</th>
                <th scope="col">Working area</th>
                <th scope="col">Expert in</th>
                <th scope="col">Ratings</th>
                <th scope="col">Action</th>
                </tr>
        </thead>
        <tbody>""")
        if mechdetails:
            for i in mechdetails:
                problem=i[4]
                mechid=i[0]
                area=i[8]
                name=i[1]
                expert=i[13]
                mechcount = f"""select finalstatus from problem where mechname='{name}' and finalstatus='solved'"""
                cur.execute(mechcount)
                count = cur.fetchall()
                counts = len(count)
                mech = f"""select stars from problem where userstatus='' and mechstatus='accepted' and finalstatus='solved' and mechname='{i[1]}'"""
                cur.execute(mech)
                mechdetails2 = cur.fetchall()
                total_stars = 0
                for stars in mechdetails2:
                    if stars[0] and stars[0].isdigit():
                        total_stars += int(stars[0])
                        fullstars = total_stars
                        average = int(fullstars) / int(counts)
                print(f"""        
                    <tr>
                    <td scope="row">{name}</td>
                    <td>{area}</td>
                    <td>{expert}</td>
                     <td>{int(average)}/5</td>
                    <td><a class="btn btn-secondary" href="./userLogin.py" style="background-color: rgba(28, 197, 200, 0.838) !important; " >Book now</a> </td>
                    """)
            print("""
                    </tbody>
                </table>""")
        else:
                 print(f"""<script>location.href="index.py"
                     alert("No mechanics currently available")
                                              </script>""")

print("""  
        <section>
            <div class="row caro mt-5 mb-5 mx-auto">

                <div id="carouselExampleFade" class="carousel slide carousel-fade mt-5">
                    <div class="carousel-inner">
                      <div class="carousel-item active d-flex align-items-center justify-content-center">
                        <img src="./assets/slide-1.png" class="d-block mt-5" width="420px" alt="..."> <div class=""><h2 class="fw-bold">Stuck?</h2> <h2> We'll Get You Back on Track!</h2></div>
                      </div>
                      <div class="carousel-item d-flex align-items-center justify-content-center">
                        <h2 class="fw-bold mt-5 ">When Your Car Stops, We Start.</h2><img src="./assets/slide-2.png" class="d-block mt-5" width="420px" alt="...">          </div>
                      <div class="carousel-item d-flex align-items-center justify-content-center">
                        <h2 class="fw-bold "> Quick Repairs,</h2>  <img src="./assets/slide-3.png" class="d-block mt-5" alt="..." width="420px"><div class=""><h2 class="fw-bold"> Right Where You Are.</h2></div>
                    </div>
                    </div>
                    <button class="carousel-control-prev" type="button" data-bs-target="#carouselExampleFade" data-bs-slide="prev">
                      <span class="carousel-control-prev-icon" aria-hidden="true"></span>
                      <span class="visually-hidden">Previous</span>
                    </button>
                    <button class="carousel-control-next" type="button" data-bs-target="#carouselExampleFade" data-bs-slide="next">
                      <span class="carousel-control-next-icon" aria-hidden="true"></span>
                      <span class="visually-hidden">Next</span>
                    </button>
                  </div>
            </div>  
        </section>
  

        

<footer>
    <p class="text-center Breakdown Assist mt-5" style="font-size: 15px; margin-top:150px !important;">
        &copy; <span id="year"></span> By Breakdown Assist.Co
    </p>
</footer>

<script>
    document.getElementById('year').textContent = new Date().getFullYear();
</script>

<script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
<script>
    AOS.init();
  </script>
</html>

""")
