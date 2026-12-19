const nutrientOptions = [
 ["Older leaves yellow evenly","Nitrogen","Check soil nitrogen availability and root health."],
 ["Older leaves yellow between green veins","Magnesium","Check magnesium and soil pH."],
 ["Young leaves yellow between green veins","Iron","Check iron availability and soil pH."],
 ["Older leaf edges brown or scorched","Potassium","Check potassium, salinity and water stress."],
 ["Older leaves dark green or purple","Phosphorus","Check phosphorus availability, soil temperature and roots."],
 ["New growth distorted","Calcium or boron","Check roots, water supply and tissue nutrients. Excess boron can be toxic."]
];
const panel=document.createElement('section');
panel.innerHTML='<h2>Check nutrient symptoms</h2><p>Choose the closest visible symptom. These are possible causes, and testing is needed to confirm them.</p><select id="symptom" aria-label="Leaf symptom"><option value="">Select a symptom</option></select><p id="nutriAdvice" role="status"></p>';
document.querySelector('footer').before(panel);
const select=document.getElementById('symptom');
nutrientOptions.forEach((row,i)=>{const option=document.createElement('option');option.value=i;option.textContent=row[0];select.append(option);});
select.onchange=()=>{const out=document.getElementById('nutriAdvice');if(select.value===''){out.textContent='';return;}const row=nutrientOptions[Number(select.value)];out.textContent='Possible nutrient issue: '+row[1]+'. '+row[2]+' Confirm with soil and tissue tests before fertilizing. Disease, pests and watering can cause similar symptoms.';};
