import avatar from '../assets/login_page_image.png'
import logo from '../assets/logo.svg'
import { PersonCircle, Lock } from 'react-bootstrap-icons'
import '../css/login.css'
import { useRef, useState } from 'react'

const handleLogin = (e, username, password, setLogIn, setError) => {
    e.preventDefault()
    console.log("clicked")
    const user = username.current.value
    const pass = password.current.value

    if (user.trim() == '') {
        username.current.className = 'invalid-input'
    }

    if (pass == '') {
        password.current.className = 'invalid-input'
    }

    setError(prev => ({ ...prev, userError: user.trim() == '', passwordError: pass == '' }))

    setLogIn((user.trim() == 'sabri32' && pass == '1234'))

}


const handleChange = (e) => {
    if (e.target.value != '')
        e.target.className = ''
}

function LoginPage({ onLogin }) {

    const userName = useRef('');
    const password = useRef('');
    const [error, setError] = useState({ userError: false, passwordError: false })


    return (
        <div id='log-in-container'>
            <div className="loginInfo">
                <header>
                    <div className="logo">
                        <img src={logo} alt="application logo" width={201} height={160} />
                    </div>
                    <h1>تسجيل دخول</h1>
                </header>
                <article className='input_logIn_field'>
                    <div className="input text">
                        <PersonCircle className='icon user-icon' />

                        <label htmlFor="user-name">
                            <p>أسم المستخدم</p>
                            <input ref={userName} type="text" name="username" maxLength={25} id="user-name" onChange={handleChange} placeholder='ادخل اسم المستخدم' />
                        </label>
                        {error.userError && <div className="error-validation">لقد أدخلت اسم مستخدم خاطئ</div>}
                    </div>
                    <div className="input password">
                        <Lock className='icon password-icon' />
                        <label htmlFor="password">
                            <p>كلمة السر</p>
                            <input ref={password} type="password" maxLength={12} name="password" id="password" onChange={handleChange} placeholder='ادخل كلمة السر ' />
                        </label>
                        {error.passwordError && <div className="error-validation">لقد أدخلت كلمة مرور خاطئة</div>}

                        <a href="#">هل نسيت كلمة السر؟</a>
                    </div>
                </article>

                <footer>
                    <button id='btn-login' type="button" onClick={(e) => handleLogin(e, userName, password, onLogin, setError)}>تسجيل </button>
                </footer>
            </div>

            <div className="image-avatra">
                <div className="avatar-img">
                    <img src={avatar} alt="log in avatar image" width={450} height={450} />
                </div>
            </div>
        </div>
    )
}


export default LoginPage 