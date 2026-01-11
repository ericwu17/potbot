import React, { useEffect, useState } from 'react'
import { ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'
import { useParams, useLocation } from 'react-router-dom'


// PlantDetails component
// Props: plantID, plantName


function formatISODate(date) {
    // Returns YYYY-MM-DD
    return date.toISOString().slice(0, 10)
}

export default function PlantDetails() {
    const params = useParams()
    const loc = useLocation()
    const resolvedPlantID = params.plantID
    const resolvedPlantName = (loc.state && loc.state.plantName) || ''

    const now = new Date()
    const defaultEnd = now.toISOString()
    const defaultStartDate = new Date(now.getTime() - 200 * 24 * 60 * 60 * 1000)   // 200 Days
    const defaultStart = defaultStartDate.toISOString()

    const [startDate, setStartDate] = useState(defaultStart)
    const [endDate, setEndDate] = useState(defaultEnd)
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState(null)
    const [logs, setLogs] = useState(null)

    const [latestMoisture, setLatestMoisture] = useState(null);
    const [latestTemp, setLatestTemp] = useState(null);
    const [latestHumidity, setLatestHumidity] = useState(null);
    const [latestLight, setLatestLight] = useState(null);



    useEffect(() => {
        if (!resolvedPlantID) {
            setError('Missing plant id')
            return
        }
        setLoading(true)
        setError(null)

        fetch('/api/get_plant_logs', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            credentials: 'include',
            body: JSON.stringify({
                plantID: resolvedPlantID,
                startDate: new Date(startDate).toISOString(),
                endDate: new Date(endDate).toISOString(),
            })
        })
            .then(res => {
                if (!res.ok) throw new Error('failed to fetch logs')
                return res.json()
            })
            .then(data => {
                setLogs(data)
            })
            .catch(err => {
                console.warn(err)
                setError('Could not fetch logs')
                setLogs(null)
            })
            .finally(() => setLoading(false))
    }, [resolvedPlantID, startDate, endDate])

    function issueCommand(plantID, command) {
        fetch('/api/issue_command', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            credentials: 'include',
            body: JSON.stringify({
                plantID,
                command
            })
        })
            .then(res => {
                if (!res.ok) throw new Error('failed to issue command')
                alert(`Command "${command}" issued to plant ${plantID} with name ${resolvedPlantName}`)
            })
            .catch(err => {
                console.warn(err)
                alert(`Could not issue command "${command}" to plant ${plantID} with name ${resolvedPlantName}`)
            })
    }

    // Get latest light
    useEffect(() => {
        if (!logs || !logs.light) {
            return;
        }
        const lightMap = {};
        logs.light.forEach(entry => (lightMap[entry.time] = entry.val));
        const times = Object.keys(lightMap).sort();
        const sortedLightTimes = Object.keys(lightMap).sort();
        if (times.length > 0) {
            const latestTime = sortedLightTimes[sortedLightTimes.length - 1];
            setLatestLight(lightMap[latestTime]);
        } else {
            setLatestLight(null);
        }
    }, [logs]);

    // Get latest moisture
    useEffect(() => {
        if (!logs || !logs.moisture) {
            return;
        }
        const moistureMap = {};
        logs.moisture.forEach(entry => (moistureMap[entry.time] = entry.val));
        const times = Object.keys(moistureMap).sort();
        const sortedMoistureTimes = Object.keys(moistureMap).sort();
        if (times.length > 0) {
            const latestTime = sortedMoistureTimes[sortedMoistureTimes.length - 1];
            setLatestMoisture(moistureMap[latestTime]);
        } else {
            setLatestMoisture(null);
        }
    }, [logs]);

    // Get latest temperature
    useEffect(() => {
        if (!logs || !logs.temp) {
            return;
        }
        const tempMap = {};
        logs.temp.forEach(entry => (tempMap[entry.time] = entry.val));
        const times = Object.keys(tempMap).sort();
        const sortedTempTimes = Object.keys(tempMap).sort();
        if (times.length > 0) {
            const latestTime = sortedTempTimes[sortedTempTimes.length - 1];
            setLatestTemp(tempMap[latestTime]);
        } else {
            setLatestTemp(null);
        }
    }, [logs]);

    // Get latest humidity
    useEffect(() => {
        if (!logs || !logs.humidity) {
            return;
        }
        const humidityMap = {};
        logs.humidity.forEach(entry => (humidityMap[entry.time] = entry.val));
        const times = Object.keys(humidityMap).sort();
        const sortedHumidityTimes = Object.keys(humidityMap).sort();
        if (times.length > 0) {
            const latestTime = sortedHumidityTimes[sortedHumidityTimes.length - 1];
            setLatestHumidity(humidityMap[latestTime]);
        } else {
            setLatestHumidity(null);
        }
    }, [logs]);

    

    var details = null;

    if (loading) {
        details = <div>Loading...</div>;
    } else if (error) {
        details = <div className="error">Error: {error}</div>;
    } else {
        console.log(JSON.stringify(logs));
        
        // Transform logs data for Recharts
        const chartData = [];
        const allTimes = new Set();
        
        if (logs) {
            // Collect all unique timestamps
            if (logs.light) logs.light.forEach(entry => allTimes.add(entry.time));
            if (logs.moisture) logs.moisture.forEach(entry => allTimes.add(entry.time));
            if (logs.temp) logs.temp.forEach(entry => allTimes.add(entry.time));
            if (logs.humidity) logs.humidity.forEach(entry => allTimes.add(entry.time));
            
            // Create a map for each sensor type by timestamp
            const lightMap = {};
            const moistureMap = {};
            const tempMap = {};
            const humidityMap = {};
            
            if (logs.light) logs.light.forEach(entry => lightMap[entry.time] = entry.val);
            if (logs.moisture) logs.moisture.forEach(entry => moistureMap[entry.time] = entry.val);
            if (logs.temp) logs.temp.forEach(entry => tempMap[entry.time] = entry.val);
            if (logs.humidity) logs.humidity.forEach(entry => humidityMap[entry.time] = entry.val);
            
            // Build chart data array
            Array.from(allTimes)
                .sort()
                .forEach(time => {
                    const dataPoint = { time };
                    if (lightMap[time] !== undefined) dataPoint.light = lightMap[time];
                    if (moistureMap[time] !== undefined) dataPoint.moisture = moistureMap[time];
                    if (tempMap[time] !== undefined) dataPoint.temp = tempMap[time];
                    if (humidityMap[time] !== undefined) dataPoint.humidity = humidityMap[time];
                    chartData.push(dataPoint);
                });

            // convert times in chartData from UTC strings to local time
            chartData.forEach(entry => {
                const localDate = new Date(entry.time);
                entry.time = localDate.toLocaleString();
            });
        }
        
        details = (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
                {/* Light Chart */}
                <div>
                    <h3>Light Intensity</h3>
                    <ResponsiveContainer width="100%" height={300}>
                        <ScatterChart data={chartData}>
                            <CartesianGrid strokeDasharray="3 3" />
                            <XAxis dataKey="time" />
                            <YAxis label={{ value: 'Light (lux)', angle: -90, position: 'insideLeft' }} />
                            <Tooltip />
                            <Legend />
                            <Scatter name="Light Intensity" dataKey="light" fill="#8884d8" />
                        </ScatterChart>
                    </ResponsiveContainer>
                </div>
                
                {/* Moisture Chart */}
                <div>
                    <h3>Soil Moisture</h3>
                    <ResponsiveContainer width="100%" height={300}>
                        <ScatterChart data={chartData}>
                            <CartesianGrid strokeDasharray="3 3" />
                            <XAxis dataKey="time" />
                            <YAxis label={{ value: 'Moisture (%)', angle: -90, position: 'insideLeft' }} />
                            <Tooltip />
                            <Legend />
                            <Scatter name="Soil Moisture" dataKey="moisture" fill="#82ca9d" />
                        </ScatterChart>
                    </ResponsiveContainer>
                </div>
                
                {/* Temperature Chart */}
                <div>
                    <h3>Temperature</h3>
                    <ResponsiveContainer width="100%" height={300}>
                        <ScatterChart data={chartData}>
                            <CartesianGrid strokeDasharray="3 3" />
                            <XAxis dataKey="time" />
                            <YAxis label={{ value: 'Temperature (°F)', angle: -90, position: 'insideLeft' }} />
                            <Tooltip />
                            <Legend />
                            <Scatter name="Temperature" dataKey="temp" fill="#ffc658" />
                        </ScatterChart>
                    </ResponsiveContainer>
                </div>

                {/* Humidity Chart */}
                <div>
                    <h3>Humidity</h3>
                    <ResponsiveContainer width="100%" height={300}>
                        <ScatterChart data={chartData}>
                            <CartesianGrid strokeDasharray="3 3" />
                            <XAxis dataKey="time" />
                            <YAxis label={{ value: 'Humidity (%)', angle: -90, position: 'insideLeft' }} />
                            <Tooltip />
                            <Legend />
                            <Scatter name="Humidity" dataKey="humidity" fill="#ff7300" />
                        </ScatterChart>
                    </ResponsiveContainer>
                </div>
            </div>
        );
    }



    return (
        <div>
            {/* A button to issue a "water plant" command */}
            <button onClick={() => issueCommand(resolvedPlantID, "WATER")}>Water {resolvedPlantName}</button>

            {/* Latest sensor quick-bars (show if value not null) */}
            {(latestLight !== null || latestMoisture !== null || latestTemp !== null || latestHumidity !== null) && (
                <div style={{ display: 'flex', gap: '16px', marginTop: '12px', flexWrap: 'wrap' }}>
                    {latestLight !== null && (
                        <div style={{ minWidth: 180, flex: 1 }}>
                            <div style={{ fontSize: 13, marginBottom: 6 }}><strong>Light</strong> — {latestLight} lux</div>
                            <div style={{ background: '#eee', borderRadius: 6, height: 16, overflow: 'hidden' }}>
                                <div style={{ width: `${Math.min(100, Math.round((latestLight / 1000) * 100))}%`, height: '100%', background: '#8884d8' }} />
                            </div>
                        </div>
                    )}

                    {latestMoisture !== null && (
                        <div style={{ minWidth: 180, flex: 1 }}>
                            <div style={{ fontSize: 13, marginBottom: 6 }}><strong>Moisture</strong> — {latestMoisture}%</div>
                            <div style={{ background: '#eee', borderRadius: 6, height: 16, overflow: 'hidden' }}>
                                <div style={{ width: `${Math.min(100, Math.round(latestMoisture))}%`, height: '100%', background: '#82ca9d' }} />
                            </div>
                        </div>
                    )}

                    {latestTemp !== null && (
                        <div style={{ minWidth: 180, flex: 1 }}>
                            <div style={{ fontSize: 13, marginBottom: 6 }}><strong>Temperature</strong> — {latestTemp} °F</div>
                            <div style={{ background: '#eee', borderRadius: 6, height: 16, overflow: 'hidden' }}>
                                <div style={{ width: `${Math.min(100, Math.max(0, Math.round(((latestTemp - 30) / 70) * 100)))}%`, height: '100%', background: '#ffc658' }} />
                            </div>
                        </div>
                    )}

                    {latestHumidity !== null && (
                        <div style={{ minWidth: 180, flex: 1 }}>
                            <div style={{ fontSize: 13, marginBottom: 6 }}><strong>Humidity</strong> — {latestHumidity}%</div>
                            <div style={{ background: '#eee', borderRadius: 6, height: 16, overflow: 'hidden' }}>
                                <div style={{ width: `${Math.min(100, Math.round(latestHumidity))}%`, height: '100%', background: '#ff7300' }} />
                            </div>
                        </div>
                    )}
                </div>
            )}

            <div>
                <h1>
                    Data for {resolvedPlantName}:
                </h1>
            </div>

            {/* TODO: add some toggles and/or inputs here to allow users to customize chart time range... */}
            {/* TODO: show some stats about the data (we might want to show the mean or sum?) */}

            {/* Charts */}
            {details}
        </div>
    );
}
