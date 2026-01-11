import React, { useEffect, useState } from 'react'


const PLANT_EMOJIS = {
    "basil" : "🌿",
    "succulent": "🌵",
    "tomato": "🍅",
};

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
    
    function PlantIcon ( {plant}) {
        let plantID = plant.plantID;
        let plantName = plant.plantName;
        let type = plant.type;

        let emoji = PLANT_EMOJIS[type] || '😀';

        return (
            <button key={plantID || i} className="plant-tile" onClick={() => window.location.href = `/plants/${plantID}`}>
                <div className="plant-icon" aria-hidden="true">{emoji}</div>
                <div className="plant-name">{plantName}</div>
                <div className="plant-type small muted">{type}</div>
            </button>
        );
    }

    return (
    <>
        {plants && plants.length > 0 ? (
        <div>
            <h3>Your plants</h3>
            <p>Click a plant to view details.</p>
            <div className="plant-grid">
            {plants.map(p => <PlantIcon plant={p} />)}
            </div>
        </div>
        ) : (
        <>
            <h3>Welcome. This is a blank page, since you don't have any plants yet.</h3>
        </>
        )}
        <div style={{ marginBottom: 16 }}></div>
        <p>You're logged in as: {user.username}</p>
    </>
    );
}