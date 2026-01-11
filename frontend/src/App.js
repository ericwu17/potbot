import React, { useEffect, useState } from 'react'
import Landing from './Landing'
import AddPlant from './AddPlant'
import PlantDetails from './PlantDetails'
import { Routes, Route, Link, useNavigate, useLocation } from 'react-router-dom'

function Navbar({ user, onLogout }) {
  return (
    <div className="nav">
      <div>
        <Link to="/">potbot</Link>
      </div>
      <div>
        <span style={{ marginRight: 12 }}></span>
        <Link to="/add">Add a new plant</Link>
        <span style={{ marginRight: 12 }}></span>
        <a href="#" onClick={(e) => { e.preventDefault(); onLogout() }}>Logout</a>
      </div>
    </div>
  )
}

function App() {
  // user state and a wrapper setter that persists to localStorage
  const [user, setUserState] = useState(null)
  const [loading, setLoading] = useState(true)
  const [plants, setPlants] = useState(null)

  const navigate = useNavigate()
  const location = useLocation()

  function setUser(u) {
    // update React state and persist minimal user info locally
    setUserState(u)
    try {
      if (u) {
        localStorage.setItem('potbot_user', JSON.stringify(u))
      } else {
        localStorage.removeItem('potbot_user')
      }
    } catch (e) {
      // ignore storage errors
      console.warn('localStorage error', e)
    }
  }

  useEffect(() => {
    // hydrate from localStorage first so UI feels instantaneous on refresh
    try {
      const cached = localStorage.getItem('potbot_user')
      if (cached) {
        setUser(JSON.parse(cached))
      }
    } catch (e) {
      // ignore
    }

    // then verify the session with the server and correct state if needed
    fetch('/api/me', { credentials: 'include' })
      .then(res => {
        if (!res.ok) {
          throw new Error('no session')
        }
        return res.json()
      })
      .then(u => {
        // set verified user
        setUser(u)
      })
      .catch(err => {
        // server says unauthenticated -> clear any cached user
        setUser(null)
      })
      .finally(() => setLoading(false))
  }, [])

  // fetch plants when we have a logged-in user and are on the home route
  useEffect(() => {
    if (!user) {
      setPlants(null)
      return
    }
    if (location.pathname !== '/') return

    fetch('/api/get_all_my_plants', { credentials: 'include' })
      .then(res => {
        if (!res.ok) throw new Error('failed')
        return res.json()
      })
      .then(data => setPlants(data))
      .catch(err => {
        console.warn('could not fetch plants', err)
        setPlants([])
      })
  }, [user, location.pathname])

  async function logout() {
    await fetch('/api/logout', { method: 'POST', credentials: 'include' })
    setUser(null)
    navigate('/')
  }

  if (loading) return <div className="container">Loading...</div>

  if (!user) return <Landing setUser={setUser} />

  return (
    <div style={{ height: '100%' }}>
      <Navbar user={user} onLogout={logout} />
      <div className="container">
        <Routes>
          <Route path="/" element={(
            <>
              {plants && plants.length > 0 ? (
                <div>
                  <h3>Your plants</h3>
                  <p>To do: implement this page as a list of icons, and also show the "last connected" time of each plant.</p>
                  <ul>
                    {plants.map((p, i) => (
                      <li key={i}>
                        {p.plantName} of type: {p.type}
                        <Link style={{ marginLeft: 12 }} to={{ pathname: `/plants/${p.plantID}` }} state={{ plantName: p.plantName }}>Details</Link>
                      </li>
                    ))}
                  </ul>
                </div>
              ) : (
                <>
                  <h3>Welcome. This is a blank page, since you don't have any plants yet.</h3>
                </>
              )}
              <p>You're logged in as: {user.username}</p>
            </>
          )} />

          <Route path="/add" element={<AddPlant onDone={() => navigate('/')} />} />

          <Route path="/plants/:plantID" element={<PlantDetails />} />

          <Route path="*" element={<div>Not found</div>} />
        </Routes>
      </div>
    </div>
  )
}

export default App
