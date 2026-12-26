const form = document.querySelector('#location-form')
form.addEventListener('submit', locationgeo)

function locationgeo(event) {
    event.preventDefault();

    navigator.geolocation.getCurrentPosition(
        (pos) => {
            const { latitude, longitude, accuracy } = pos.coords;

            document.querySelector('#id_latitude').value = latitude;
        document.querySelector('#id_longitude').value = longitude;
        document.querySelector('#id_accuracy').value = accuracy;

            form.submit();
        },
        (error) => console.error(error.message),
        { enableHighAccuracy: true, timeout: 10000, maximumAge:0 }
    );
}
