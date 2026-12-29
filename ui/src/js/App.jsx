import IndexPage from "./index_page"
import LoginPage from "./LogIn"
import { useState } from "react"

function App() {
  const [isLogedIn, setLogIn] = useState(false)
  return (<>


    {
      isLogedIn ? < IndexPage /> : < LoginPage onLogin={setLogIn} />
    }

  </>)
}

export default App
