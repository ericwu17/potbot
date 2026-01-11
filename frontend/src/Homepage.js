import React, { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'


export function Homepage( {user} ) {
    const [plants, setPlants] = useState(null);

    // fetch plants 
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
    

    return (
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
    );
}