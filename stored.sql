DELIMITER $$

CREATE PROCEDURE AddSeniorWithAutoID (
    IN in_first_name VARCHAR(100),
    IN in_last_name VARCHAR(100),
    IN in_suffix VARCHAR(20),
    IN in_middle_name VARCHAR(100),
    IN in_gender VARCHAR(10),
    IN in_address VARCHAR(100),
    IN in_sss VARCHAR(10),
    IN in_gsis VARCHAR(10),
    IN in_social_pension VARCHAR(10),
    IN in_indigent VARCHAR(10),
    IN in_status VARCHAR(20),
    IN in_birthday DATE,
    IN in_age INT,
    IN in_id_pic BLOB,
    IN in_signature BLOB,
    IN in_thumbmark BLOB
)
BEGIN
    DECLARE prefix VARCHAR(20);
    DECLARE last_id_number INT DEFAULT 0;
    DECLARE new_id_number INT;
    DECLARE new_brgy_id VARCHAR(30);

    -- Barangay prefix map (partial; you can expand this)
	SET prefix = CASE in_address
		WHEN 'Agot' THEN 'AC-AGT'
		WHEN 'Agumaymayan' THEN 'AC-AGU'
		WHEN 'Amoingon' THEN 'AC-AMN'
		WHEN 'Apitong' THEN 'AC-APT'
		WHEN 'Balagasan' THEN 'AC-BAL'
		WHEN 'Balaring' THEN 'AC-BLR'
		WHEN 'Balimbing' THEN 'AC-BLM'
		WHEN 'Balogo' THEN 'AC-BLG'
		WHEN 'Bamban' THEN 'AC-BAM'
		WHEN 'Bangbangalon' THEN 'AC-BAN'
		WHEN 'Bantad' THEN 'AC-BND'
		WHEN 'Bantay' THEN 'AC-BNY'
		WHEN 'Bayuti' THEN 'AC-BAY'
		WHEN 'Binunga' THEN 'AC-BIN'
		WHEN 'Boi' THEN 'AC-BOI'
		WHEN 'Boton' THEN 'AC-BOT'
		WHEN 'Buliasnin' THEN 'AC-BUL'
		WHEN 'Bunganay' THEN 'AC-BUN'
		WHEN 'Caganhao' THEN 'AC-CAG'
		WHEN 'Canat' THEN 'AC-CAN'
		WHEN 'Catubugan' THEN 'AC-CAT'
		WHEN 'Cawit' THEN 'AC-CAW'
		WHEN 'Daig' THEN 'AC-DAI'
		WHEN 'Daypay' THEN 'AC-DAY'
		WHEN 'Duyay' THEN 'AC-DUY'
		WHEN 'Hinapulan' THEN 'AC-HIN'
		WHEN 'Ihatub' THEN 'AC-IHA'
		WHEN 'Isok' THEN 'AC-ISKI'
		WHEN 'Isok II Poblacion' THEN 'AC-ISKII'
		WHEN 'Laylay' THEN 'AC-LAY'
		WHEN 'Lupac' THEN 'AC-LUP'
		WHEN 'Mahinhin' THEN 'AC-MAH'
		WHEN 'Mainit' THEN 'AC-MAI'
		WHEN 'Malbog' THEN 'AC-MLG'
		WHEN 'Maligaya' THEN 'AC-MGY'
		WHEN 'Malusak' THEN 'AC-MLK'
		WHEN 'Mansiwat' THEN 'AC-MAN'
		WHEN 'Mataas na Bayan' THEN 'AC-MNB'
		WHEN 'Maybo' THEN 'AC-MAY'
		WHEN 'Mercado' THEN 'AC-MER'
		WHEN 'Murallon' THEN 'AC-MUR'
		WHEN 'Ogbac' THEN 'AC-OGB'
		WHEN 'Pawa' THEN 'AC-PAW'
		WHEN 'Pili' THEN 'AC-PIL'
		WHEN 'Poctoy' THEN 'AC-POC'
		WHEN 'Poras' THEN 'AC-POR'
		WHEN 'Puting Buhangin' THEN 'AC-PUB'
		WHEN 'Puyog' THEN 'AC-PUY'
		WHEN 'Sabong' THEN 'AC-SAB'
		WHEN 'San Miguel' THEN 'AC-SML'
		WHEN 'Santol' THEN 'AC-SNL'
		WHEN 'Sawi' THEN 'AC-SAW'
		WHEN 'Tabi' THEN 'AC-TAB'
		WHEN 'Tabigue' THEN 'AC-TBG'
		WHEN 'Tagwak' THEN 'AC-TAG'
		WHEN 'Tambunan' THEN 'AC-TAM'
		WHEN 'Tampus' THEN 'AC-TMS'
		WHEN 'Tanza' THEN 'AC-TNZ'
		WHEN 'Tugos' THEN 'AC-TGS'
		WHEN 'Tumagabok' THEN 'AC-TMK'
		WHEN 'Tumapon' THEN 'AC-TMN'
		ELSE 'AC-UNK'
	END;


    -- Get the latest ID number used for this prefix
    SELECT
        IFNULL(MAX(CAST(SUBSTRING_INDEX(brgy_id, '-', -1) AS UNSIGNED)), 0)
    INTO last_id_number
    FROM senior_citizens_new
    WHERE brgy_id LIKE CONCAT(prefix, '-%');

    SET new_id_number = last_id_number + 1;
    SET new_brgy_id = CONCAT(prefix, '-', LPAD(new_id_number, 4, '0'));

    -- Insert the new senior
    INSERT INTO senior_citizens_new (
        brgy_id, first_name, last_name, suffix, middle_name,
        gender, address, sss, gsis, social_pension, indigent,
        status, birthday, age, id_pic, signature, thumbmark
    ) VALUES (
        new_brgy_id, in_first_name, in_last_name, in_suffix, in_middle_name,
        in_gender, in_address, in_sss, in_gsis, in_social_pension, in_indigent,
        in_status, in_birthday, in_age, in_id_pic, in_signature, in_thumbmark
    );
END$$

DELIMITER ;
