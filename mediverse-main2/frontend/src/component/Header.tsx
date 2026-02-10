// // // import React from 'react';
// // // import { useNavigate, Link } from 'react-router-dom';
// // // import BubbleChartIcon from '@mui/icons-material/BubbleChart';
// // // import { AppBar, Toolbar, Button, Typography, Box } from '@mui/material';
// // // import UserIcon from '/assets/user-icons.png'; // Adjust path based on your folder structure

// // // const Header: React.FC = () => {
// // //   const navigate = useNavigate();

// // //   const handleLogout = () => {
// // //     // 🔐 Clear the token or any other auth data
// // //     localStorage.removeItem('access_token');

// // //     // 🔁 Redirect to logina
// // //     navigate('/login');
// // //   };

// // //   return (
// // //     <AppBar
// // //       position="static"
// // //       elevation={0}
// // //       sx={{
// // //         bgcolor: '#fff',
// // //         borderBottom: '1px solid #e0e0e0',
// // //       }}
// // //     >
// // //       <Toolbar sx={{ display: 'flex', justifyContent: 'space-between' }}>
// // //         {/* Left side: Icon + Title */}
// // //         <Box sx={{ display: 'flex', alignItems: 'center', textDecoration: 'none' }}>
// // //           <BubbleChartIcon sx={{ color: '#1e0acc', mr: 1 }} />
// // //           <Typography
// // //             variant="h6"
// // //             component={Link}
// // //             to="/"
// // //             sx={{ color: '#1e0acc', fontWeight: 'bold', textDecoration: 'none' }}
// // //           >
// // //             Mediverse
// // //           </Typography>
// // //         </Box>

// // //         {/* Right side: Logout button */}
// // //        <Button
// // //   variant="outlined"
// // //   onClick={handleLogout}
// // //   sx={{
// // //     borderColor: 'white',
// // //     color: '#1e0acc',
// // //     textTransform: 'none',
// // //     fontWeight: '500',
// // //     padding: '6px 12px',
// // //     minWidth: '40px',
// // //     // '&:hover': {
// // //     //   borderColor: '#1e0acc',
// // //     //   backgroundColor: 'rgba(30, 10, 204, 0.04)',
// // //     // },
// // //   }}
// // // >
// // //   <img
// // //     src={UserIcon}
// // //     alt="User Icon"
// // //     style={{ width: '30px', height: '30px' }}
// // //   />
// // // </Button>

// // //       </Toolbar>
// // //     </AppBar>
// // //   );
// // // };

// // // export default Header;

// // import React, { useState } from 'react';
// // import { useNavigate, Link } from 'react-router-dom';
// // import BubbleChartIcon from '@mui/icons-material/BubbleChart';
// // import { AppBar, Toolbar, Button, Typography, Box, Menu, MenuItem, IconButton } from '@mui/material';
// // import UserIcon from '/assets/user-icons.png'; // Adjust the path if needed

// // const Header: React.FC = () => {
// //   const navigate = useNavigate();
// //   const [anchorEl, setAnchorEl] = useState<null | HTMLElement>(null);

// //   const handleMenuOpen = (event: React.MouseEvent<HTMLElement>) => {
// //     setAnchorEl(event.currentTarget);
// //   };

// //   const handleMenuClose = () => {
// //     setAnchorEl(null);
// //   };

// //   const handleLogout = () => {
// //     localStorage.removeItem('access_token');
// //     navigate('/login');
// //   };

// //   const handleProfile = () => {
// //     handleMenuClose();
// //     navigate('/profile'); // Adjust route if different
// //   };

// //   return (
// //     <AppBar
// //       position="static"
// //       elevation={0}
// //       sx={{
// //         bgcolor: '#fff',
// //         borderBottom: '1px solid #e0e0e0',
// //       }}
// //     >
// //       <Toolbar sx={{ display: 'flex', justifyContent: 'space-between' }}>
// //         {/* Left side: Logo + Title */}
// //         <Box sx={{ display: 'flex', alignItems: 'center', textDecoration: 'none' }}>
// //           <BubbleChartIcon sx={{ color: '#1e0acc', mr: 1 }} />
// //           <Typography
// //             variant="h6"
// //             component={Link}
// //             to="/"
// //             sx={{ color: '#1e0acc', fontWeight: 'bold', textDecoration: 'none' }}
// //           >
// //             Mediverse
// //           </Typography>
// //         </Box>

// //         {/* Right side: User icon with dropdown */}
// //         <IconButton onClick={handleMenuOpen} sx={{ p: 0 }}>
// //           <img
// //             src={UserIcon}
// //             alt="User Icon"
// //             style={{ width: '30px', height: '30px', borderRadius: '50%' }}
// //           />
// //         </IconButton>

// //         {/* Dropdown Menu */}
// //         <Menu
// //   anchorEl={anchorEl}
// //   open={Boolean(anchorEl)}
// //   onClose={handleMenuClose}
// //   anchorOrigin={{ vertical: 'bottom', horizontal: 'right' }}
// //   transformOrigin={{ vertical: 'top', horizontal: 'right' }}
// //   PaperProps={{
// //     sx: {
// //       mt: 3,
// //       width: 120, // set your desired width here
// //     },
// //   }}
// // >
// //   <MenuItem onClick={handleProfile}>Profile</MenuItem>
// //   <MenuItem onClick={handleLogout}>Logout</MenuItem>
// // </Menu>

// //       </Toolbar>
// //     </AppBar>
// //   );
// // };

// // export default Header;

// import React, { useState } from 'react';
// import { useNavigate, Link } from 'react-router-dom';
// import BubbleChartIcon from '@mui/icons-material/BubbleChart';
// import { AppBar, Toolbar, Button, Typography, Box, Menu, MenuItem, IconButton } from '@mui/material';
// import UserIcon from '/assets/user-icons.png'; // Adjust the path if needed

// const Header: React.FC = () => {
//   const navigate = useNavigate();
//   const [anchorEl, setAnchorEl] = useState<null | HTMLElement>(null);
//   const username = localStorage.getItem('username') || 'User'; // Fetch username from localStorage

//   const handleMenuOpen = (event: React.MouseEvent<HTMLElement>) => {
//     setAnchorEl(event.currentTarget);
//   };

//   const handleMenuClose = () => {
//     setAnchorEl(null);
//   };

//   const handleLogout = () => {
//     localStorage.removeItem('access_token');
//     localStorage.removeItem('refresh_token');
//     localStorage.removeItem('user_id');
//     localStorage.removeItem('username');
//     handleMenuClose();
//     navigate('/login');
//   };

//   const handleProfile = () => {
//     handleMenuClose();
//     navigate('/profile'); // Adjust route if different
//   };

//   return (
//     <AppBar
//       position="static"
//       elevation={0}
//       sx={{
//         bgcolor: '#fff',
//         borderBottom: '1px solid #e0e0e0',
//       }}
//     >
//       <Toolbar sx={{ display: 'flex', justifyContent: 'space-between' }}>
//         {/* Left side: Logo + Title */}
//         <Box sx={{ display: 'flex', alignItems: 'center', textDecoration: 'none' }}>
//           <BubbleChartIcon sx={{ color: '#1e0acc', mr: 1 }} />
//           <Typography
//             variant="h6"
//             component={Link}
//             to="/"
//             sx={{ color: '#1e0acc', fontWeight: 'bold', textDecoration: 'none' }}
//           >
//             Mediverse
//           </Typography>
//         </Box>

//         {/* Right side: User icon with dropdown */}
//         <IconButton onClick={handleMenuOpen} sx={{ p: 0 }}>
//           <img
//             src={UserIcon}
//             alt="User Icon"
//             style={{ width: '30px', height: '30px', borderRadius: '50%' }}
//           />
//         </IconButton>

//         {/* Dropdown Menu */}
//         <Menu
//           anchorEl={anchorEl}
//           open={Boolean(anchorEl)}
//           onClose={handleMenuClose}
//           anchorOrigin={{ vertical: 'bottom', horizontal: 'right' }}
//           transformOrigin={{ vertical: 'top', horizontal: 'right' }}
//           PaperProps={{
//             sx: {
//               mt: 3,
//               width: 120,
//             },
//           }}
//         >
//           <MenuItem onClick={handleProfile}>{username}</MenuItem>
//           <MenuItem onClick={handleLogout}>Logout</MenuItem>
//         </Menu>
//       </Toolbar>
//     </AppBar>
//   );
// };

// export default Header;
import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import BubbleChartIcon from '@mui/icons-material/BubbleChart';
import AccountCircleIcon from '@mui/icons-material/AccountCircle';
import LogoutIcon from '@mui/icons-material/Logout';
import { AppBar, Toolbar, Button, Typography, Box, Menu, MenuItem, IconButton, ListItemIcon } from '@mui/material';
import UserIcon from '/assets/user-icons.png'; // Adjust the path if needed

const Header: React.FC = () => {
  const navigate = useNavigate();
  const [anchorEl, setAnchorEl] = useState<null | HTMLElement>(null);
  const username = localStorage.getItem('username') || 'User'; // Fetch username from localStorage

  const handleMenuOpen = (event: React.MouseEvent<HTMLElement>) => {
    setAnchorEl(event.currentTarget);
  };

  const handleMenuClose = () => {
    setAnchorEl(null);
  };

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('user_id');
    localStorage.removeItem('username');
    handleMenuClose();
    navigate('/login');
  };

  const handleProfile = () => {
    handleMenuClose();
    navigate('/profile'); // Adjust route if different
  };

  return (
    <AppBar
      position="static"
      elevation={0}
      sx={{
        bgcolor: '#fff',
        borderBottom: '1px solid #e0e0e0',
      }}
    >
      <Toolbar sx={{ display: 'flex', justifyContent: 'space-between' }}>
        {/* Left side: Logo + Title */}
        <Box sx={{ display: 'flex', alignItems: 'center', textDecoration: 'none' }}>
          <BubbleChartIcon sx={{ color: '#1e0acc', mr: 1 }} />
          <Typography
            variant="h6"
            component={Link}
            to="/"
            sx={{ color: '#1e0acc', fontWeight: 'bold', textDecoration: 'none' }}
          >
            Mediverse
          </Typography>
        </Box>

        {/* Right side: User icon with dropdown */}
        <IconButton onClick={handleMenuOpen} sx={{ p: 0 }}>
          <img
            src={UserIcon}
            alt="User Icon"
            style={{ width: '30px', height: '30px', borderRadius: '50%' }}
          />
        </IconButton>

        {/* Dropdown Menu */}
        <Menu
          anchorEl={anchorEl}
          open={Boolean(anchorEl)}
          onClose={handleMenuClose}
          anchorOrigin={{ vertical: 'bottom', horizontal: 'right' }}
          transformOrigin={{ vertical: 'top', horizontal: 'right' }}
          PaperProps={{
            sx: {
              mt: 3,
              width: 150,
            },
          }}
        >
          <MenuItem onClick={handleProfile}>
            <ListItemIcon>
              <AccountCircleIcon fontSize="small" />
            </ListItemIcon>
            {username}
          </MenuItem>
          <MenuItem onClick={handleLogout}>
            <ListItemIcon>
              <LogoutIcon fontSize="small" />
            </ListItemIcon>
            Logout
          </MenuItem>
        </Menu>
      </Toolbar>
    </AppBar>
  );
};

export default Header;
