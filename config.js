// ASETUKSET – muokkaa näitä
window.CONFIG = {
  beforeMin: 90,        // maksu alkaa ennen tapahtumaa
  afterMin: 30,         // ja päättyy tapahtuman jälkeen
  durationMin: 150,     // kesto, jos loppuaikaa ei tiedetä
  allDay: ["08:00", "22:00"], // jos kellonaikaa ei tiedetä
  days: 7,              // tänään + näin monta päivää
  price: "Hinta vaihtelee, tarkista kyltti tai ParkMan",
  freeWords: ["Tampere Cup", "harjoitus"], // nämä eivät maksa
  // Säännölliset rajoitukset, 0=su ... 6=la
  // esim. { day: 1, from: "08:00", to: "16:00", title: "Rajoitus" }
  weekly: []
};
